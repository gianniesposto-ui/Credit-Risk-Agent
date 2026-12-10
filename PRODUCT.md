# PRODUCT.md — Credit Risk Intelligence Lab v2.0
Status: REVIEW CANDIDATE — not approved for implementation.
Supersedes provisional v0.1 upon owner approval; Git history preserves prior baseline. Sources: docs/PRODUCT_VISION_V02.md, docs/KNOWLEDGE.md (K01–K09), docs/BUSINESS_CONTEXT.md (BC01–BC05). Original historical approved local specification remains unrecovered.

## 1. Product mission
Build an educational corporate credit-risk application that enables a banking IT/business analyst to understand, reproduce and challenge financial-data processing, quantitative models and independent risk assessments. A fictional Swiss SME lender provides context. The product is not a production underwriting system, regulatory model or automated lending authority.

## 2. Users and outcomes
Primary: learner/business analyst; quantitative analyst mode: train and compare models; model validator mode: challenge methodology; credit risk reviewer mode: inspect evidence and draft independent review. These are learning perspectives, not real bank access roles. The learner must explain inputs, transformations, model outputs, limitations and the division between deterministic tools, ML and LLMs.

## 3. Functional requirements
All requirements below are mandatory for the complete educational product unless explicitly deferred. MVP1 = quantitative foundation; MVP2 = banking simulation and agentic review. IDs are stable.

| ID | Stage | Requirement | Trace | Acceptance |
|---|---|---|---|---|
| FR01 | MVP1 | Import approved local dataset; record hash, provenance, license, schema, target, horizon and timing | K01,K03 | Invalid schema rejected; unknown metadata visible; license gate before redistribution |
| FR02 | MVP1 | Data dictionary and ratio explorer, distributions, class balance, correlation, missing/constant values | K02,K03 | Unknown units not invented; report reconciles with input counts |
| FR03 | MVP1 | Versioned quality gate and Bronze/Silver/Gold lineage | K03 | Invalid/nonfinite values flagged; transformations reproducible; raw source unchanged |
| FR04 | MVP1 | Stratified reproducible train/validation/test protocol; leakage register; train-only preprocessing | K03,K04 | Disjoint partitions; fitted transforms never use held-out rows; exposed test labeled exploratory |
| FR05 | MVP1 | Majority baseline, logistic regression, random forest, XGBoost on common partitions | K04,BC03 | Same target and split; configurations, seeds, versions and artifacts recorded |
| FR06 | MVP1 | Compare ROC-AUC, average precision, confusion matrix, precision, recall, specificity, Brier and calibration | K05,BC03 | Counts reconcile; undefined metrics handled; uncertainty and class imbalance visible |
| FR07 | MVP1 | Threshold sandbox and review workload; validation-only threshold selection | K05,BC03 | Flag count and error counts update; test threshold frozen; no unapproved cost/capacity defaults |
| FR08 | MVP1 | Frozen-model case scoring with schema validation and global/local explanations | K06,BC03 | Same input/model yields reproducible score within tolerance; attribution scale/reference disclosed; no causal claims |
| FR09 | MVP1 | Synthetic drift scenario and monitoring limitations | K06,BC05 | Synthetic data clearly marked; distribution shift distinguished from observed performance degradation |
| FR10 | MVP2 | Synthetic facility simulator with PD, LGD, EAD, horizon and simplified EL | K07,BC01 | PD 3%, LGD 40%, EAD CHF500000 => CHF6000; invalid bounds rejected; no classifier-to-PD conversion |
| FR11 | MVP2 | Fictional new/renewal case workspace with supplied financial evidence and facility assumptions | K02,K07,BC01,BC02 | Missing prior values remain unknown; synthetic and historical data visibly separated |
| FR12 | MVP2 | Versioned illustrative deterministic policy checks with pass/fail/unknown | K08,BC04 | Missing inputs produce unknown; every result references rule version and evidence |
| FR13 | MVP2 | LLM drafts independent assessment from approved structured evidence | K08,K09,BC04 | Unsupported facts rejected or flagged; conflicting/missing evidence leads to abstention; no autonomous approval |
| FR14 | MVP2 | Harness validates contracts, tool permissions, execution trace, errors and human review gate | K09,BC04 | Injection, timeout, invalid output and unavailable provider fail safely; no decision without human review |
| FR15 | Both | Knowledge center and guided exercises integrated into screens | K01–K09 | Each screen explains purpose, inputs, outputs, limitations and exercise; glossary distinguishes score, PD, EL, ECL, RWA |
| FR16 | Both | Export reproducible benchmark and case evidence reports | K03,K05,K08,K09 | Report includes run/case IDs, data/model/policy versions, limitations and review status; no sensitive data |

## 4. User journey and UI
Home learning map; Financial Analysis; Data Engineering; Credit Risk Simulator; ML Lab; Model Validation (including explanation and drift); Independent Risk Review; AI Agent & Harness; Knowledge Center. Eight functional areas plus home. Persistent run/case context and provenance labels. Display loading, empty, error, incomplete and completed states; do not silently substitute synthetic values. User can work through quantitative and agent labs separately. Framework and visual design deferred to UI_DESIGN.md.

## 5. Data and calculation boundaries
Historical dataset is bankruptcy classification; target horizon, feature availability, license and definitions must be verified. No genuine loan terms, collateral, customer identity or longitudinal observations assumed. Synthetic inputs segregated and labeled. Score is not regulatory PD; simplified EL is not IFRS9 ECL; no regulatory RWA engine. Actual regulatory specifics require separate verification. No raw dataset or restricted course material in public repository.

## 6. Nonfunctional requirements
NFR01 reproducibility: versioned data, split, config, environment and artifacts; tolerance documented before testing.
NFR02 traceability: evidence IDs, source, transformations, model and policy version, review state.
NFR03 security/privacy: local approved data only; secrets outside repository; least privilege; no raw data sent to LLM by default; provider approval required.
NFR04 reliability: explicit errors, no fabricated fallback, safe abstention, deterministic calculations testable without LLM.
NFR05 usability: readable labels, accessible controls, clear provenance and limitations; no hidden processing state.
NFR06 maintainability: separate data, model, policy, orchestration and UI modules; contracts before implementation.
NFR07 evaluation: automated unit, integration, negative-path and UI end-to-end tests; independent human review of agent outputs; no invented performance targets.
NFR08 cost: mock/dry-run available; real LLM calls require approved budget/provider; usage recorded.

## 7. Release sequence and gates
G0 discovery: owner approves PRODUCT.md, business scenarios and open decisions; no coding before approval.
G1 design: approve use cases, data contracts, model design, architecture, harness, UI and test strategy.
G2 MVP1: FR01–09, relevant FR15–16; reproducible benchmark, validated case scoring, known limitations. Exposed test cannot be represented as independent confirmation.
G3 MVP2: FR10–14, remaining FR15–16; synthetic simulator, policy and agent review, human gate; mock evaluation before real provider.
G4 full educational release: end-to-end scenario BC01–05 tests, requirements-to-test traceability, documented installation and demo, unresolved limitations disclosed. No production/regulatory readiness claim.

## 8. Out of scope
Real credit approval, customer onboarding, live bank integrations, regulatory capital or IFRS9 production calculations, real portfolio monitoring, deployment to a bank, real customer data, autonomous policy changes. Renewal and drift are synthetic exercises. No requirement to build actual CRM or loan origination systems.

## 9. Decisions requiring owner approval
D01 confirm product name, primary persona and two-MVP sequence.
D02 verify dataset license, source, target horizon and feature timing; decide independent validation strategy.
D03 approve illustrative policy, review capacity and error-cost assumptions; historical 10% capacity and 25x cost are proposals only.
D04 approve LLM provider, privacy and cost controls; no real calls until approval.
D05 choose UI framework and deployment scope after design.
D06 reconcile unrecovered original November specifications if found; record conflicts explicitly.
D07 confirm learning objectives and test acceptance tolerances in subsequent design documents.

## 10. Change control
This is a requirements baseline candidate, not an implementation instruction. Existing code remains exploratory. Older roadmap, architecture and agent instructions may conflict and must be reconciled before implementation. No code modified by this revision.
