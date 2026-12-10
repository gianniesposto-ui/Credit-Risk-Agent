# Data contracts v0.1

Proposed interfaces: financial input (entity_id, as_of_date, schema_version, indicators with units and provenance); score evidence (run_id, model_version, target_definition, horizon nullable, score, calibrated_probability nullable, explanation, warnings); policy evidence (policy_version, rule_id, outcome pass/fail/unknown, evidence references); review output (findings, evidence references, missing inputs, limitations, approval_status pending). Reject invalid schemas; never fabricate missing fields.
