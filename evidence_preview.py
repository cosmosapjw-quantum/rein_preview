#!/usr/bin/env python3
"""REIN public evidence-record subset, adapted from run_record.py (v1.4.1).

Only structural consistency of a disposable record is checked. This program
never runs recorded commands, authenticates identity strings, proves a
scientific result, or implements the full harness.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

# Shared basic verdict vocabulary and duplicate-key helper from run_record.py.
VERDICTS={'PASS','FAIL','CONCERN','NOT_RUN','NOT_APPLICABLE'}

def no_duplicates(pairs):
    obj={}
    for key,value in pairs:
        if key in obj:raise ValueError('duplicate JSON key: '+key)
        obj[key]=value
    return obj

def validate(x:Any)->list[str]:
    """Check the reduced public schema, not the private record format."""
    if not isinstance(x,dict):return ['root must be object']
    errors=[]
    def fail(s):errors.append(s)
    def nonempty(s):return isinstance(s,str) and bool(s.strip())
    def array(obj,key,label):
        value=obj.get(key)
        if not isinstance(value,list):fail(label+'.'+key+' must be array');return []
        return value
    def refs(obj,key,label):
        values=array(obj,key,label)
        if any(not nonempty(v) for v in values):fail(label+'.'+key+' must contain nonempty string IDs')
        good=[v for v in values if nonempty(v)]
        if len(good)!=len(set(good)):fail(label+'.'+key+' duplicate reference')
        return good
    required={'schema','dependencies','evidence','executions','tests'}
    if set(x)!=required:fail('unexpected or missing root fields')
    if x.get('schema')!='public-evidence-1':fail('unsupported preview schema')
    data={k:array(x,k,'root') for k in required-{'schema'}}
    depmap={};evmap={};execmap={};testmap={};allids=set()
    for key,target in [('dependencies',depmap),('evidence',evmap),('executions',execmap),('tests',testmap)]:
        for i,item in enumerate(data[key]):
            label=f'{key}[{i}]'
            if not isinstance(item,dict):fail(label+' must be object');continue
            ident=item.get('id')
            if not nonempty(ident):fail(label+' needs id');continue
            if ident in allids:fail(label+' duplicate ID '+ident);continue
            allids.add(ident);target[ident]=item
            if key=='dependencies' and not nonempty(item.get('identity')):fail(label+' needs identity')
            if key=='evidence' and not nonempty(item.get('source')):fail(label+' needs source')
    for ident,e in evmap.items():
        label='evidence.'+ident
        dependencies=refs(e,'dependency_ids',label)
        for dep in dependencies:
            if dep not in depmap:fail(label+' unknown dependency '+dep)
        snapshot=e.get('dependency_snapshot')
        if not isinstance(snapshot,dict):fail(label+' snapshot must be object')
        elif set(snapshot)!=set(dependencies) or any(not nonempty(k) or not nonempty(v) for k,v in snapshot.items()):
            fail(label+' snapshot must cover exactly the declared dependencies')
    def check_evidence(owner,key,label,required=False,current=False):
        links=refs(owner,key,label)
        if required and not links:fail(label+' '+key+' requires evidence')
        for link in links:
            if link not in evmap:fail(label+' unknown evidence '+link);continue
            e=evmap[link];deps=refs(e,'dependency_ids','evidence.'+link)
            if current:
                snap=e.get('dependency_snapshot')
                for dep in deps:
                    if dep not in depmap:continue
                    old=snap.get(dep) if isinstance(snap,dict) else None
                    new=depmap[dep].get('identity')
                    if old!=new:fail(label+' stale or missing dependency snapshot '+link+':'+dep)
    for ident,e in execmap.items():
        label='execution '+ident
        status=e.get('status')
        if not isinstance(status,str) or status not in ('planned','running','completed','failed','interrupted','not_run'):
            fail(label+' invalid status')
        if status=='completed':
            cmd=e.get('command');good_command=nonempty(cmd) or (isinstance(cmd,list) and bool(cmd) and all(nonempty(v) for v in cmd))
            if not good_command or type(e.get('exit_code'))!=int:fail(label+' completed needs command and exit_code')
    for ident,t in testmap.items():
        label='test '+ident;verdict=t.get('verdict')
        if not isinstance(verdict,str) or verdict not in VERDICTS:fail(label+' invalid verdict')
        kind=t.get('kind')
        if kind not in ('execution','analytic'):fail(label+' invalid kind')
        if verdict in ('NOT_RUN','NOT_APPLICABLE') and not nonempty(t.get('reason')):fail(label+' unrun/not applicable needs reason')
        check_evidence(t,'evidence_ids',label,required=verdict=='PASS',current=verdict=='PASS')
        execution_ids=refs(t,'execution_ids',label)
        if verdict=='PASS' and kind=='execution' and not execution_ids:fail(label+' execution PASS needs execution_ids')
        expected=t.get('expected_exit_code',0)
        if type(expected)!=int:fail(label+' expected_exit_code must be integer')
        for eid in execution_ids:
            if eid not in execmap:fail(label+' unknown execution '+eid);continue
            execution=execmap[eid]
            if verdict=='PASS' and (execution.get('status')!='completed' or type(execution.get('exit_code'))!=int or execution.get('exit_code')!=expected):
                fail(label+' PASS conflicts with execution '+eid)
    if not testmap:fail('at least one test record required')
    return errors

def load_record(path):
    with Path(path).open(encoding='utf-8') as inp:
        return json.load(inp,object_pairs_hook=no_duplicates,
                         parse_constant=lambda s:(_ for _ in ()).throw(ValueError('nonfinite JSON constant: '+s)))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record',type=Path)
    args=parser.parse_args()
    try:errors=validate(load_record(args.record))
    except (OSError,ValueError,TypeError) as exc:errors=[str(exc)]
    print(json.dumps({'record_consistent':not errors,'errors':errors,
                      'scope':'structural checks only; no scientific validation or execution authentication'},sort_keys=True))
    return 1 if errors else 0

if __name__=='__main__':raise SystemExit(main())
