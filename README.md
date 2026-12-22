# REIN — Research preview

**Research focus:** reliability, scientific claim verification, and responsible use of AI agents in mathematical and computational research.

REIN is an ongoing research project by Jiwon Park, motivated by practical failures encountered when using language models in theoretical physics, cosmology, numerical analysis, and scientific software. Its central question is whether an AI research workflow can make useful scientific progress while keeping its claims, evidence, uncertainty, and code changes independently auditable.

This repository is a **public research overview with a limited executable evidence-record excerpt**, not the full REIN implementation, a downloadable research agent, or a claim of benchmark superiority. The private research system and unpublished research materials are not distributed here.

## Research questions

- Can an evidence-grounded research workflow improve the rate of scientifically valid error detection, repair, and regression verification over a tool-enabled model without a specialized harness?
- Can it avoid falsely rejecting correct results, overstating confidence, or introducing new scientific errors during repairs?
- Do the effects transfer across derivations, numerical experiments, and manuscript–code–data consistency tasks under matched resource budgets?

The proposed evaluation treats formal proof checking, independent symbolic/numerical calculations, physical invariants, and executable regression tests as evidence rather than relying on model agreement. A model's assertion that a check passed is not a substitute for an executed check.

## Related research

OpenAI's December 2026 study, [*Staying in the loop: Measuring human oversight of agent-mediated AI research*](https://openai.com/index/human-oversight-of-ai-research/), highlights the gap between what research agents decide and what their users understand. REIN's proposed evaluation extends this question to evidence-grounded mathematical and computational science workflows, including objective assessment of decision transparency and researcher understanding. This is a proposed extension, not a replication or a claim of affiliation with OpenAI.

## Prior public work

[Physmath-harness-marketplace](https://github.com/cosmosapjw-quantum/Physmath-harness-marketplace) contains two earlier research and scientific-coding harnesses, including structured research contracts, hypothesis management, source audits, numerical validation, independent reviews, and reproducibility closeout. The marketplace is a public software artifact; it is not a peer-reviewed evaluation of efficacy.

## Exploratory pilot (December 2026)

A preliminary study used a private, frozen 959-file corpus of two scientific manuscript packages and their associated code and archived numerical data. It contained historical, retained, and deliberately introduced defects plus preselected correct controls. Workers were instructed to find defects without receiving their locations or counts, repair the disposable copies, and supply executable regression tests. The requested worker configuration was GPT-6.2 Sol with high reasoning effort. Provider-level model identity and token telemetry were not independently verified.

All four conditions were tested on the same corpus, three runs per condition. A successful repair required detection, correction, and a targeted regression check.

| Condition | End-to-end repairs / 30 scored opportunities | Rate |
|---|---:|---:|
| No specialized harness | 15/30 | 50% |
| Earlier harness | 15/30 | 50% |
| Revised harness | 12/30 | 40% |
| Private experimental harness (limited configuration) | 18/30 | 60% |

The 30 opportunities per condition are ten reference defects repeated across three runs, **not 30 independent research problems**. The revised condition underperformed the unassisted baseline, and the private condition's observed gain is not evidence of statistically established superiority. Some mistakes escaped all four conditions; additional uncatalogued findings and harmful side effects were discovered during review. Although all preselected controls were preserved under the scoped scoring rule, the pilot does not establish a zero false-positive or collateral-damage rate. The experimental design was exploratory, with repeated runs added after the first wave. It did not independently establish cross-model or version-level generalization.

These results motivate a prospective, multi-corpus study with frozen scoring rules, resource-matched conditions, explicit uncertainty assessment, adjudication of additional findings, and hidden regression checks. The study would report negative results and trade-offs alongside improvements.

## Executable public evidence-record excerpt (v0.1)

A limited, MIT-licensed executable subset of the REIN v1.4.1 evidence-record checker is now included. It adapts the basic reference, dependency-snapshot and execution/test consistency checks from the private `run_record.py` module into a self-contained reduced public schema. The original private schema is intentionally not distributed. The excerpt does not provide agent orchestration, search, model calls, the full verification workflow, or independent proof of scientific validity.

From the repository root, with Python 3.12 (no external dependencies):

```bash
python -m unittest discover -s tests -v
python evidence_preview.py examples/consistent.json
python evidence_preview.py examples/stale.json
python evidence_preview.py examples/failed_execution.json
```

The test suite has 15 tests. The consistent record should exit 0; both intentionally inconsistent records should exit 1. These records are synthetic demonstrations, not authenticated observations or a model benchmark. Recorded commands are treated as strings and never executed.

The accompanying [portable evidence skill](skills/rein-evidence-preview/SKILL.md) explains how to use the excerpt responsibly. For independent scientific computations and public synthetic benchmark controls, see [Research Foundry Public](https://github.com/cosmosapjw-quantum/research_foundry_public).

## Intended research outputs

- A leakage-resistant evaluation protocol and release-cleared task fixtures.
- Quantitative results on scientifically valid repairs, false corrections, regression failures, uncertainty calibration, and resource cost.
- A methodological report identifying which workflow components help, fail, or transfer between scientific domains.

The preview will not expose private research strategy, unpublished manuscripts, private datasets, or active held-out benchmark answers.

*Editorial note: this overview was drafted with AI assistance from the project's recorded experimental summaries. It is an informational preview, not a formal research publication.*

