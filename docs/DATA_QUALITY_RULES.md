# Data quality rules — CR-03
Source FR01–04, AC01–04 and actual audit. Observed checks are read-only, proposed gates not implemented.
| Rule | Check | Observed | Proposed response |
|---|---|---|---|
| DQ01 | Archive identity/member | hash recorded; one CSV | reject unexpected identity/schema |
| DQ02 | Header uniqueness after trim | 0 collisions | reject collision |
| DQ03 | Numeric finite values | 0 missing/nonfinite | flag and block incompatible input |
| DQ04 | Target binary | 0/1 counts 6599/220 | reject invalid target |
| DQ05 | Duplicate rows/features | 0/0 | flag; investigate before split |
| DQ06 | Constant predictor | Net Income Flag=1 | train-only feature decision |
| DQ07 | Scale review | 24 predictors above 1 | investigate; no clipping |
| DQ08 | Provenance/license/horizon/timing | unknown | explicit unknown; no redistribution or regulatory claims |
| DQ09 | Partition isolation | not run | require disjoint row IDs and train-only fit |
| DQ10 | Synthetic separation | design only | reject unlabeled mixing |
Scale anomalies include Current Ratio max 2.75e9, Quick Ratio 9.23e9, Cash Turnover Rate 1e10. No evidence these are valid economic quantities or sentinel values. No invented bounds. Tests pending.