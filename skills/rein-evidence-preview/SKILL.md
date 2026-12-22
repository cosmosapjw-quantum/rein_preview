---
name: rein-evidence-preview
description: Check consistency of recorded scientific validation evidence and execution status without claiming independent scientific verification.
---

Use this public REIN excerpt when a research task produces an evidence record. Record dependencies and their declared identities, evidence sources with snapshots, actual execution outcomes, and test verdicts. Use the reduced public schema illustrated in `examples/consistent.json`.

Run `python evidence_preview.py <record.json>` from this repository. A nonzero exit means the record has a structural inconsistency; do not silently revise evidence to make it pass. A zero exit establishes only consistency of the submitted record. Separately execute the scientific checks and determine their scope and validity. Never treat identity strings or a reported command as proof of an actual execution.

If available, use the independent tools in Research Foundry Public for scientific checks, while keeping the record and scientific result separate.
