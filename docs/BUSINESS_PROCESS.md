# Business process — CR-02 review candidate
Source: BUSINESS_CONTEXT.md illustrative AS-IS and TO-BE; PRODUCT.md FR01–16. Not an actual bank process.
## AS-IS
Application -> collect/reconcile evidence -> ratios and applicable score -> facility assessment -> first-line assessment -> independent challenge -> authorized human decision outside lab -> monitoring when outcomes available.
## TO-BE: two distinct tracks
Quantitative: UC01 -> UC02 -> UC03/04 -> UC05 -> UC06. Historical bankruptcy dataset only; frozen model and compatible inputs required. Training is offline, not repeated per application.
Synthetic banking: UC02 -> UC07 -> UC08 -> UC09 -> human review. UC06 evidence may be attached only if compatible and clearly labeled; no mandatory link between synthetic company and historical data. Quality gate precedes use of evidence. Renewal requires supplied prior/current evidence. Drift is a separate UC05 exercise.
## Handoffs
Data quality evidence -> model-ready features -> benchmark/model artifacts -> optional score/explanation -> case evidence -> policy results -> draft -> human review. Every handoff retains provenance, version and limitations. Missing/invalid/conflicting evidence stops relevant action or produces unknown; no fabricated fallback. No automatic decision or actual monitoring. FR15/16 cross-cutting.