# v3.0.0 release validation

Local Linux validation performed with Python and Graphviz available.

| Check | Result |
|---|---|
| Metadata, links and evaluation fixtures | Passed, 16 skills |
| Toolkit and v3 regression suite | 31 passed, 0 failed, 0 skipped |
| Codebase-shrink helper suite | 12 passed, 0 failed, 0 skipped |
| Handoff example validation | Passed |
| Architecture exports | HTML, SVG, PNG generated; DOT generation tested |
| Live model evaluations | 0 of 77 executed |
| Remote GitHub Actions | Configured, not run |
| Native Corebase integration | Contract only, not tested |
| Live coding-agent installation/discovery | Path presets tested locally; agent runtime not tested |
| Distribution licensing | Owner decision pending |

Evaluation aggregation tests use synthetic fixtures and do not count as model evaluations. Renderer safety checks cover escaping and invalid graph inputs, not a full security audit. Language adapters are procedural guidance, not bundled compilers or analyzers. No upstream source repository has been modified. No production deployment or commercial distribution approval is implied.
