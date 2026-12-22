import copy,json,unittest
from pathlib import Path
from evidence_preview import validate,no_duplicates,load_record

ROOT=Path(__file__).resolve().parents[1]

class RecordChecks(unittest.TestCase):
    def setUp(self):self.r=load_record(ROOT/"examples/consistent.json")
    def test_pass(self):self.assertEqual(validate(self.r),[])
    def test_stale(self):self.assertTrue(any("stale" in s for s in validate(load_record(ROOT/"examples/stale.json"))))
    def test_failed_execution(self):self.assertTrue(any("conflicts" in s for s in validate(load_record(ROOT/"examples/failed_execution.json"))))
    def test_duplicate_json(self):
        with self.assertRaises(ValueError):json.loads('{"x":1,"x":2}',object_pairs_hook=no_duplicates)
    def test_missing_evidence(self):
        self.r["tests"][0]["evidence_ids"]=[]
        self.assertTrue(validate(self.r))
    def test_missing_execution(self):
        self.r["tests"][0]["execution_ids"]=[]
        self.assertTrue(validate(self.r))
    def test_unknown_dependency(self):
        self.r["evidence"][0]["dependency_ids"]=["missing"]
        self.assertTrue(validate(self.r))
    def test_duplicate_identifiers(self):
        self.r["evidence"].append(copy.deepcopy(self.r["evidence"][0]))
        self.assertTrue(validate(self.r))
    def test_unknown_evidence(self):
        self.r["tests"][0]["evidence_ids"]=["missing"]
        self.assertTrue(validate(self.r))
    def test_bool_exit(self):
        self.r["executions"][0]["exit_code"]=False
        self.assertTrue(validate(self.r))
    def test_reason(self):
        self.r["tests"][0]["verdict"]="NOT_RUN"
        self.assertTrue(validate(self.r))
    def test_snapshot_extra(self):
        self.r["evidence"][0]["dependency_snapshot"]["unexpected"]="x"
        self.assertTrue(validate(self.r))
    def test_malformed(self):
        for bad in (None,[],{},{"schema":"public-evidence-1","tests":None}):
            self.assertTrue(validate(bad))
    def test_historical_not_current(self):
        self.r["tests"][0]["verdict"]="CONCERN"
        self.r["dependencies"][0]["identity"]="new"
        self.assertFalse(validate(self.r))
    def test_empty(self):
        self.r["tests"]=[]
        self.assertTrue(validate(self.r))

if __name__=="__main__":unittest.main()
