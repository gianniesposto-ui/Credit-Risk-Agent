# Credit Risk Intelligence Lab — Product vision v0.2 (review candidate)
Status: discovery reset; no new implementation authorized until specification review. Existing code is exploratory and preserved.
## Purpose
An educational corporate credit-risk laboratory for a banking IT/business analyst: understand the financial signals, build and challenge quantitative models, and simulate evidence-based independent risk review. Not a lending decision system, regulatory model or production deployment.
## Source-to-requirement map
Internal source review (original materials not redistributed):
- Credit decision lecture, pages 3–14: traditional consumer score concepts, logistic baseline, tree ensembles, ROC comparison, local/global explanations, inference and data availability. Transfer methodology, not consumer FICO weights or vendor claims, to corporate data.
- ML workflow, pages 1–3: business requirement, decision-time inputs, data preparation, analytics and operational decision. Delinquency differs from bankruptcy.
- Evaluation slides, pages 1–5: explicit positive class, human disagreement, confusion matrix and performance tradeoffs. Here positive means bankruptcy, not successful payment.
- Fraud case, pages 15–63, and worked notebook: inspection, univariate/bivariate EDA, correlation, cleaning, stratified split, logistic baseline, validation/test, feature importance, drift and threshold adjustment. Transfer workflow only, not fraud features or data. Threshold changes cannot remedy all forms of drift.
- Prior project discussions: banking data lineage, PD/LGD/EAD/ECL/RWA, standardized vs internal approaches, second-line challenge and agent governance. These are proposed extensions, not all established by the course files.
## Seven labs
1 Financial analysis: data dictionary, ratio families, company profile and missing evidence. Do not invent units or raw balance sheets.
2 Data engineering: source-to-validated-to-consumption lineage, schema, quality, leakage and reproducibility. Bronze/Silver/Gold as conceptual layers, local Python implementation.
3 Quantitative risk: separate synthetic exposure simulator (EL=PD*LGD*EAD with explicit horizon/assumptions) from observed bankruptcy labels. Explain IFRS9 and Basel concepts without claiming regulatory calculations. Standardized approach and IRB are not competing ML classifiers.
4 ML: baseline majority and logistic, RF and XGBoost, train-only preprocessing, validation thresholds, comparative metrics and workload. Existing exposed test is exploratory; independent confirmation needed.
5 Model validation: discrimination, calibration, uncertainty, temporal leakage, SHAP global/local, drift scenarios, model limitations. SHAP is not causal. No invented performance or temporal data.
6 Independent review: case evidence, versioned illustrative policy, exceptions, challenge, abstention, human sign-off. Separate first-line assessment from independent challenge; no automatic approval.
7 Agentic AI: deterministic tools for math and policy, LLM for evidence-grounded draft, harness for contracts, permissions, evaluation and audit. No fabricated evidence or claims of compliance.
## UI journey
Home learning map; data audit and ratio explorer; model benchmark and threshold sandbox; company score and explanation; synthetic exposure simulator; independent review and evidence trail; learning glossary. Every screen answers what, why, inputs, outputs, limitations and a practical exercise.
## Data boundaries
Recovered archive has 6819 observations and 95 predictors per preliminary audit. Verify source/license, target horizon, feature definitions and timing. No genuine loan terms, collateral, LGD/EAD or longitudinal monitoring assumed. Synthetic cases labeled and segregated. No raw data or proprietary materials in public repository.
## Acceptance gates
Each lab has documented inputs, reproducible output, failure cases and learning exercise. Data contracts and test strategy approved before coding. Benchmark reproducibility, independent validation limitations, no unsupported PD claims, evidence traceability, abstention and human review tested. UI end-to-end tested. No production claim.
## Open decisions
Confirm target persona and scope; approve lab sequence; confirm illustrative threshold/cost assumptions; verify data provenance; choose LLM provider only after security and cost review. Streamlit is provisional. No new code in this increment.
