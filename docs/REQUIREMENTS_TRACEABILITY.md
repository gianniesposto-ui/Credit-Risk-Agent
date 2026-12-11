# Requirements traceability — CR-02 review candidate
Source: PRODUCT.md v2.0, KNOWLEDGE.md, BUSINESS_CONTEXT.md, USE_CASES.md. AC identifiers match FR numbers; test design pending CR-07.
| FR | Knowledge | Scenario | UC | Acceptance |
|---|---|---|---|---|
| FR01 | K01, K03 | BC03, BC04 | UC01 | AC01 |
| FR02 | K01, K03, K02 | BC03, BC04, BC01, BC02 | UC01, UC02 | AC02 |
| FR03 | K01, K03, K02 | BC03, BC04, BC01, BC02 | UC01, UC02 | AC03 |
| FR04 | K03, K04, K05 | BC03 | UC03, UC04 | AC04 |
| FR05 | K03, K04, K05 | BC03 | UC03, UC04 | AC05 |
| FR06 | K04, K05, K06 | BC03, BC05 | UC04, UC05 | AC06 |
| FR07 | K04, K05, K06 | BC03, BC05 | UC04, UC05 | AC07 |
| FR08 | K06 | BC03 | UC06 | AC08 |
| FR09 | K05, K06 | BC03, BC05 | UC05 | AC09 |
| FR10 | K07 | BC01, BC02 | UC07 | AC10 |
| FR11 | K02, K03, K07, K08 | BC01, BC02, BC04 | UC02, UC07, UC08 | AC11 |
| FR12 | K08 | BC01, BC02, BC04 | UC08 | AC12 |
| FR13 | K08, K09 | BC04 | UC09 | AC13 |
| FR14 | K08, K09 | BC04 | UC09 | AC14 |
| FR15 | K01–K09 (cross-cutting) | BC01–05 | UC01–09 | AC15 |
| FR16 | K01–K09 (cross-cutting) | BC01–05 | UC01–09 | AC16 |
NFR01–08 -> AC-N01–08; cross-cutting. Mapping is design coverage, not execution evidence. FR15/16 apply to relevant outputs of every UC. No requirements removed.