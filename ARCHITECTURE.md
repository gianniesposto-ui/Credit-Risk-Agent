# Architecture v0.1

Financial inputs -> schema and quality gate -> preprocessing and inference -> explainability -> evidence bundle. Independent policy engine consumes validated inputs and versioned rules. Harness orchestrates evidence -> LLM report draft -> evaluation gate -> human review. Fail closed on missing mandatory evidence. Log run ID, model/data/policy versions and approval state without secrets. Separate training and inference. Proposed architecture, not implemented.
