# Reconstructed requirements — review candidate

Not a verbatim copy of the approved November 1 product.md v1.0. Historical requirements: company bankruptcy classification from financial indicators; score, analyst alert, financial signals, input-quality warnings; notebook and report deliverables, executed in VS Code. Professional objective: understand quantitative risk workflows and support them from IT.

Compare Altman-style proxy (only if inputs support it), logistic regression, random forest and boosting. Separate development and untouched test data before fitted transformations. Assess recall, precision, PR-AUC, ROC-AUC, calibration (Brier/log loss), false alarms and missed bankruptcies. Explain model outputs and document monitoring and limitations. Historical dataset description (~6800 companies, 95 indicators, ~3% bankrupt) is unverified. No 12-month PD claim without verified target horizon and calibration.

Historical proposals, not approved constraints: 80/20 split; missed bankruptcy cost 25 times false alarm; review capacity 10%. Validate before applying. Minimum historical milestone: dataset audit and at least two approaches compared on development data.

Later extension: independent risk assessment agent with deterministic policy checks, evidence-grounded draft, abstention and human review. Keep separate from original course deliverable. No production/regulatory approval claims.
