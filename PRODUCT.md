# Product baseline v0.1

Provisional reconstruction pending reconciliation with prior approved local specifications.

## MVP 1
Compare logistic regression, random forest and XGBoost on corporate financial indicators. Verify dataset license, provenance, target and horizon; prevent leakage; use consistent held-out ROC-AUC, PR-AUC, recall and calibration metrics. Explain predictions with SHAP. Bankruptcy classification is not automatically calibrated 12-month PD.

## MVP 2
Validate financial inputs, retrieve scoring evidence, apply versioned deterministic policy rules, draft independent risk review with evidence references and missing-data flags. Human approval required; no automated credit decision. LGD/EAD/loss calculations require explicit compatible assumptions.

Acceptance: reproducible runs, documented limitations, versioned evidence, tests and no unsupported claims.
