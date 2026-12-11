# Use cases — CR-02 review candidate
Sources: PRODUCT.md v2.0, BUSINESS_CONTEXT.md BC01–05, KNOWLEDGE.md K01–09. Nine approved planning topics; no new business facts.
FR15 and FR16 apply across all cases: learning explanation/exercise and relevant versioned evidence export. NFR01–08 apply according to PRODUCT.md. All flows are specifications, not executed tests.

## UC01 — Dataset intake
- Trace: FR01 FR02 FR03; K01 K03; BC03 BC04.
- Actor: Learner / IT data.
- Preconditions/input: Local archive and metadata.
- Main flow: Record hash and metadata; validate schema; profile counts; retain raw source; publish quality evidence.
- Exception/acceptance: Reject invalid schema; unknown license/horizon/timing visible; no redistribution.
- Learning exercise: Reconcile counts and identify missing provenance.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC02 — Financial analysis
- Trace: FR02 FR03 FR11; K02 K03; BC01 BC02.
- Actor: Credit analyst.
- Preconditions/input: Validated ratios or supplied synthetic financial evidence.
- Main flow: Explore distributions; inspect ratio families; compare only documented reference or supplied periods.
- Exception/acceptance: Unknown units and missing prior values remain unknown; no invented balance sheet.
- Learning exercise: Explain leverage and cash generation without causal claims.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC03 — Traditional scoring
- Trace: FR04 FR05; K03 K04; BC03.
- Actor: Quantitative analyst.
- Preconditions/input: Validated features and target.
- Main flow: Create disjoint split; fit train-only transforms; train majority and logistic baselines; record configuration.
- Exception/acceptance: Stop on leakage or invalid target; exposed test marked exploratory.
- Learning exercise: Explain majority baseline and logistic coefficients.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC04 — ML comparison
- Trace: FR04 FR05 FR06 FR07; K04 K05; BC03.
- Actor: Quantitative analyst.
- Preconditions/input: Same partitions and baseline artifacts.
- Main flow: Train forest and XGBoost; compare common metrics; select threshold on validation; freeze before test.
- Exception/acceptance: No test tuning or unapproved capacity/cost; undefined metrics explicit.
- Learning exercise: Compare recall and workload.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC05 — Model challenge
- Trace: FR06 FR07 FR09; K05 K06; BC03 BC05.
- Actor: Model validator.
- Preconditions/input: Benchmark and synthetic drift inputs.
- Main flow: Check discrimination, calibration, uncertainty and limitations; simulate distribution change; record challenge.
- Exception/acceptance: No temporal validation claim or observed performance drift without outcomes.
- Learning exercise: Distinguish distribution shift from performance deterioration.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC06 — Individual score
- Trace: FR08; K06; BC03.
- Actor: Credit analyst / model validator.
- Preconditions/input: Frozen model and compatible validated feature vector.
- Main flow: Validate schema; score; provide local and global explanation with reference and output scale.
- Exception/acceptance: Reject incompatible or incomplete input; no causal claim or regulatory PD.
- Learning exercise: Explain attribution versus business interpretation.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC07 — Facility simulation
- Trace: FR10 FR11; K07; BC01 BC02.
- Actor: Credit analyst.
- Preconditions/input: Explicit synthetic PD LGD EAD horizon and supplied evidence.
- Main flow: Validate assumptions; calculate simplified EL; display assumptions separately from classifier.
- Exception/acceptance: Reject invalid bounds or incompatible horizon; no inferred PD or IFRS9 ECL.
- Learning exercise: Reproduce CHF6000 example.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC08 — Independent review
- Trace: FR11 FR12; K08; BC01 BC02 BC04.
- Actor: Second-line reviewer.
- Preconditions/input: Case evidence and approved illustrative policy.
- Main flow: Inspect scope, completeness and uncertainty; apply rules; record pass/fail/unknown and evidence; escalate.
- Exception/acceptance: Missing evidence => unknown; no policy invented or automatic approval.
- Learning exercise: Challenge missing feature timing.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.

## UC09 — AI-assisted review
- Trace: FR13 FR14; K08 K09; BC04.
- Actor: Second-line reviewer.
- Preconditions/input: Approved structured evidence and permitted tools.
- Main flow: Validate input; draft assessment; validate output and evidence; record trace; route to human review.
- Exception/acceptance: Injection, timeout, invalid output, unavailable provider or conflict => safe failure/abstention; no real calls without approval.
- Learning exercise: Submit conflicting evidence and verify escalation.
- Output: versioned evidence or explicit blocked/unknown state; no credit decision.