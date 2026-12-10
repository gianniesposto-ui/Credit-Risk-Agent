# Credit Risk Knowledge Book v0.1
Discovery baseline — original educational synthesis; not a reproduction of restricted teaching materials. Source scope: four course PDFs and MLS_8 notebook structure, plus prior project decisions. Banking extensions below are conceptual background, not regulatory verification. No code changes.

## 1. Business problem and target
A lender needs to assess a firm's financial distress risk before committing exposure. The loan-delinquency workflow illustrates why the decision point determines available inputs. Delinquency, legal bankruptcy and regulatory default are distinct events. Our dataset labels bankruptcy; horizon and feature timing remain unverified. Requirement K01: record target definition, observation date, horizon and provenance, and show unknowns explicitly. Exercise: identify which information would have been available at application.

## 2. Financial analysis
Corporate ratios cover profitability, leverage, liquidity, efficiency and solvency. A ratio is not a causal explanation or a full balance sheet. Compare a company's ratios with a documented reference population; do not infer currency, accounting period or absolute financial amounts from normalized values. K02: dictionary, units, missing definitions, distribution and case profile. Exercise: explain how rising debt and falling cash generation might jointly increase concern.

## 3. Data engineering
The ML workflow connects business requirements, data preparation, analytics and decision. The fraud notebook illustrates inspection, univariate and bivariate analysis, correlation, feature preparation and splitting. Transfer these methods, not fraud features. Bronze: immutable source; Silver: validated schema and quality flags; Gold: versioned model-ready features. Fit learned preprocessing on training only. K03: lineage, quality report, leakage register, reproducible split and transformation metadata. Exercise: identify a feature available only after the outcome.

## 4. Traditional scoring and ML
Consumer scoring is a useful conceptual example, not a corporate rating specification. Logistic regression models log odds as a linear combination of features; sigmoid maps them to a score between zero and one. Random forest averages many randomized trees; gradient boosting builds trees sequentially to improve an objective. Nonlinear interactions may improve discrimination but increase complexity. K04: majority baseline, logistic challenger comparison with forest and boosting, identical evaluation protocol. Exercise: compare recall and workload at a fixed review capacity. Do not equate score with calibrated regulatory PD.

## 5. Evaluation and validation
Define positive class first: bankruptcy here, unlike the successful-payment convention in the evaluation deck. TP = bankrupt flagged, FP = nonbankrupt flagged, FN = bankrupt missed, TN = nonbankrupt not flagged. Precision=TP/(TP+FP); recall=TP/(TP+FN); specificity=TN/(TN+FP). Accuracy can hide rare-event failure. ROC-AUC measures ranking, average precision summarizes precision-recall performance; Brier score assesses squared probability error. Choose thresholds using validation, not test. Report uncertainty, calibration and operational flag rate. Existing benchmark test has been exposed; independent confirmation requires new data. K05: confusion matrix, threshold sandbox, calibration and limitations. Exercise: explain why two models with equal recall can create different workload.

## 6. Explainability and monitoring
SHAP attributes model output relative to a reference; global importance and local contributions answer different questions. Neither establishes causality. Coefficient interpretation depends on scale and correlations. Monitor input distribution, outcome rates, performance and calibration when outcomes become available. Threshold changes may adjust workload but cannot repair every drift. K06: case explanation, global explanation, synthetic drift scenario clearly labeled, review triggers. Exercise: distinguish a model attribution from a business explanation.

## 7. Banking risk measures (project extension)
PD is default probability over a defined horizon; LGD is loss fraction conditional on default; EAD is exposure at default. Simplified expected loss = PD x LGD x EAD with compatible assumptions. IFRS 9 ECL includes probability-weighted discounted cash shortfalls, forward-looking scenarios and staging; Basel capital and RWA are separate. Standardized and IRB approaches differ in regulatory treatment, not merely choice of classifier. K07: separate synthetic simulator, explicit assumptions, no regulatory outputs. Exercise: PD 3%, LGD 40%, EAD CHF500000 gives illustrative EL CHF6000.

## 8. Independent risk review (project extension)
First line owns business risk; second line provides independent oversight and challenge, with exact mandates varying by institution. A model output is evidence, not a lending decision. Review data completeness, model scope, policy exceptions, uncertainty and rationale. K08: versioned illustrative policy, evidence references, unknown state, human review. Exercise: challenge a high score with missing feature timing.

## 9. Agentic AI (project extension)
Deterministic tools calculate and check rules; LLM drafts interpretation from evidence; orchestration controls sequence; harness enforces schemas, permissions, failure handling and evaluation. No unsupported facts, automated approvals or real customer data. K09: structured evidence contract, abstention, audit trail, injection tests, human gate. Exercise: submit conflicting evidence and verify that the agent flags rather than resolves it by invention.

## 10. Product traceability
K01–K03 -> data audit and financial explorer; K04–K06 -> benchmark, threshold and explanation screens; K07 -> synthetic risk simulator; K08–K09 -> independent review and agent workspace. Every screen includes purpose, inputs, outputs, limitations and exercise. Acceptance requires reproducible outputs and failure tests, not merely visual completion.

## Source and gap register
Reviewed source headings and extracted text: credit decision deck pp3–14; ML Workflows pp1–3; evaluation deck pp1–5; fraud case pp15–63 and notebook markdown phases 1–13. Notebook not rerun in this increment. Full page-by-page visual verification and historical conversation reconciliation outstanding. Dataset license, feature timing, horizon and dictionary unresolved. Regulatory specifics and JHU agent material require separate source verification. No proprietary files or verbatim slide content committed. Existing implementation remains exploratory; no new coding until product requirements are approved.

## Expanded study notes — index
The original K01–K09 baseline above remains the traceability reference. The following chapters expand the project recap; they are preliminary study notes, not independently verified source transcriptions.
- [01_CREDIT_RISK_BANKING](knowledge/01_CREDIT_RISK_BANKING.md)
- [02_FINANCIAL_DATA_ENGINEERING](knowledge/02_FINANCIAL_DATA_ENGINEERING.md)
- [03_SCORING_MACHINE_LEARNING](knowledge/03_SCORING_MACHINE_LEARNING.md)
- [04_MODEL_VALIDATION_EXPLAINABILITY](knowledge/04_MODEL_VALIDATION_EXPLAINABILITY.md)
- [05_RISK_GOVERNANCE_AGENTIC_AI](knowledge/05_RISK_GOVERNANCE_AGENTIC_AI.md)
- [06_LEARNING_ROADMAP](knowledge/06_LEARNING_ROADMAP.md)
