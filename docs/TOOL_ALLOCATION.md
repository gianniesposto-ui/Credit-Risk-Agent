# CR-05 Tool allocation — logical design candidate
Source K09, FR10–14, DATA_CONTRACTS and MODEL_ARTIFACTS. Proposed logical interfaces, not implemented tools.
| Capability | Owner | Input | Output |
|---|---|---|---|
| validate_case | deterministic | case snapshot/schema | quality evidence |
| calculate_el | deterministic | synthetic PD/LGD/EAD/compatible horizon | calculation evidence or blocked |
| score_case | frozen ML pipeline | compatible historical predictor vector | score evidence |
| explain_score | model explainer | model and compatible vector | attribution evidence or unavailable |
| evaluate_policy | deterministic | approved policy and evidence | pass/fail/unknown |
| draft_review | LLM/mock | approved minimized evidence packet | structured draft |
| validate_draft | harness | draft and packet | validation result |
| record_review | human-controlled workflow | draft and reviewer action | review record |
Orchestrator chooses permitted steps by case state, not arbitrary LLM tool execution. LLM has no direct write, policy edit, model training, raw dataset, network or credit decision permissions. Tools reject incompatible input and return explicit failure; no fallback fabricated values. Real provider disabled until D04 approval. FR14/NFR03/04/08.