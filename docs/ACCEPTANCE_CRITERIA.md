# Acceptance criteria — CR-02 review candidate
Source: PRODUCT.md v2.0 acceptance column and NFR01–08. Specifications only; all tests NOT RUN. Test fixtures, tolerances and detailed automation deferred.
- AC01 (FR01): Invalid schema rejected; unknown metadata visible; license gate before redistribution.
- AC02 (FR02): Unknown units not invented; profile counts reconcile.
- AC03 (FR03): Invalid/nonfinite flagged; reproducible transforms; raw unchanged.
- AC04 (FR04): Disjoint splits; train-only fitted transforms; exposed test exploratory.
- AC05 (FR05): Same target/split; configurations, seeds, versions and artifacts recorded.
- AC06 (FR06): Counts reconcile; undefined metrics handled; uncertainty and imbalance visible.
- AC07 (FR07): Flag/error counts update; validation selection; frozen test threshold; no unapproved cost/capacity.
- AC08 (FR08): Frozen score reproducible within approved tolerance; attribution reference/scale; no causal claims.
- AC09 (FR09): Synthetic drift labeled; no observed performance claim without outcomes.
- AC10 (FR10): Illustrative CHF6000 arithmetic; reject invalid bounds; explicit compatible horizon for simulation; no classifier PD.
- AC11 (FR11): Missing prior values unknown; historical/synthetic separated.
- AC12 (FR12): Missing inputs unknown; rule version and evidence referenced.
- AC13 (FR13): Unsupported facts rejected/flagged; conflict or missing evidence abstention; no autonomous approval.
- AC14 (FR14): Injection/timeout/invalid output/unavailable provider safe failure; human gate.
- AC15 (FR15): Each screen purpose, inputs, outputs, limitations, exercise; glossary distinctions.
- AC16 (FR16): Export IDs, versions, limitations, review status; no sensitive data.
## Nonfunctional acceptance
- AC-N01: reproduce with versioned inputs/environment and approved tolerance.
- AC-N02: trace evidence IDs, sources, transformations, versions and review state.
- AC-N03: approved local data, no committed secrets, least privilege, no raw LLM data by default.
- AC-N04: explicit errors, safe abstention, deterministic calculations independently testable.
- AC-N05: readable accessible controls and visible processing/provenance states.
- AC-N06: separate modules and approved contracts before implementation.
- AC-N07: unit/integration/negative/UI tests and independent human review; no invented performance targets.
- AC-N08: mock mode, approved provider/budget before real calls, recorded usage.
All pending execution. Policy, cost, tolerance and provider decisions remain open.