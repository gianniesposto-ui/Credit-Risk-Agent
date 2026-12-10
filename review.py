import math
def assess(entity,score,threshold,verified):
    valid=bool(entity.strip()) and all(isinstance(v,(int,float)) and math.isfinite(v) and 0<=v<=1 for v in (score,threshold))
    outcome="unknown" if not valid or not verified else ("alert" if score>=threshold else "below_threshold")
    return {"case_reference":entity,"policy_version":"illustrative-v1","outcome":outcome,"score":score if valid else None,"threshold":threshold if valid else None,"evidence_verified_by_user":bool(verified),"approval_status":"pending_human_review","limitations":["Manually supplied evidence","Not regulatory PD","No automated credit decision"],"draft":"Evidence incomplete; abstain." if outcome=="unknown" else "Illustrative threshold triggered; investigate." if outcome=="alert" else "Below illustrative threshold; independent review still required."}
