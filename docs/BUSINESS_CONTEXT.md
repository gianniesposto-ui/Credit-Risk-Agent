# Business Context v0.1 — review candidate
Derived from PRODUCT_VISION_V02.md and KNOWLEDGE.md (K01–K09). Fictional Swiss commercial bank serving SMEs; no representation of an actual bank or its policies. Educational scope only.

## Business problem
Assess corporate financial distress before granting or renewing credit; independently challenge the evidence, model applicability and policy exceptions. The historical bankruptcy dataset supports an offline classification experiment, not actual underwriting, longitudinal monitoring or regulatory PD.

## Actors and responsibilities
Relationship manager collects application and evidence; first-line credit analyst assesses borrower and facility; quantitative risk team develops and maintains models; independent model validation challenges methodology and performance; second-line credit risk reviews risk and policy exceptions according to illustrative mandate; delegated human authority decides; IT/data team owns integration, lineage and operational controls. Actual organizational mandates vary.

## Illustrative AS-IS
1. Receive application, borrower financial statements and requested facility.
2. Collect and reconcile source data, identify missing evidence.
3. Derive ratios and run applicable score/rating model.
4. Assess facility terms, collateral, exposure and loss assumptions separately.
5. Produce first-line assessment.
6. Independent challenge checks scope, evidence, uncertainty and illustrative policy.
7. Authorized human decides outside the prototype.
8. Monitor portfolio and outcomes when available; simulated only here.

## TO-BE laboratory
A data quality gate produces versioned evidence. A quantitative benchmark compares logistic regression, random forest and XGBoost. Individual score and explanations use a frozen model and validated schema. A separate synthetic simulator demonstrates PD/LGD/EAD and simplified expected loss. A deterministic policy engine returns pass/fail/unknown with evidence. An LLM drafts an independent review using only approved evidence; harness validates output and routes incomplete/conflicting cases to human review. No automatic credit approval.

## Systems and data
Conceptual source systems: CRM, loan origination, financial statements, collateral and exposure systems, data platform, risk engine and reporting. Actual implementation is local Python and licensed dataset; other systems are simulated. Bronze/Silver/Gold represent lineage stages, not a requirement for Databricks. No genuine customer identifiers, loan amounts, collateral or dated default outcomes assumed. Synthetic inputs visibly labeled.

## Business scenarios
BC01 new facility: fictional SME requests CHF 500000; synthetic PD 3%, LGD 40%, EAD CHF500000 yields simplified EL CHF6000. Do not derive PD from bankruptcy classifier.
BC02 renewal: compare supplied synthetic prior/current ratios; no invented historical observations.
BC03 model challenge: compare discrimination, calibration, missed failures and review workload; flag unavailable temporal validation.
BC04 missing evidence or policy exception: abstain, identify missing fields and escalate.
BC05 drift: simulate distribution change; do not claim observed production drift.

## Success criteria
User can trace an input through quality, score, explanation, policy and human review; reproduce benchmark; explain difference between score, PD, EL, IFRS9 ECL and RWA; identify limitations and distinguish deterministic/ML/LLM responsibilities. No claim of measured business benefit. Each scenario must have acceptance tests, including negative paths.

## Open decisions
Confirm personas, scope and illustrative policy with owner. Actual regulatory jurisdiction details and source/license require verification. No code changes. Existing implementation remains exploratory; requirements approval precedes implementation.