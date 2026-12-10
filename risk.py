import argparse, json, hashlib, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, roc_auc_score, brier_score_loss, confusion_matrix, precision_score, recall_score
from xgboost import XGBClassifier

def load(path):
    with zipfile.ZipFile(path) as z:
        with z.open('data.csv') as f: df=pd.read_csv(f)
    df.columns=df.columns.str.strip()
    if not df.columns.is_unique or set(df['Bankrupt?']) != {0,1} or not np.isfinite(df.to_numpy(dtype=float)).all(): raise ValueError('Invalid dataset')
    return df

def metrics(y,p,t):
    pred=p>=t
    tn,fp,fn,tp=confusion_matrix(y,pred,labels=[0,1]).ravel()
    return dict(roc_auc=roc_auc_score(y,p),pr_auc=average_precision_score(y,p),brier=brier_score_loss(y,p),precision=precision_score(y,pred,zero_division=0),recall=recall_score(y,pred,zero_division=0),tn=int(tn),fp=int(fp),fn=int(fn),tp=int(tp),flag_rate=float(pred.mean()))

def threshold(y,p):
    # Illustrative review capacity, not approved policy. Choose on validation only.
    candidates=np.r_[np.unique(p),np.nextafter(max(p),np.inf)]
    return float(max((t for t in candidates if (p>=t).mean()<=.10),key=lambda t:(recall_score(y,p>=t,zero_division=0),precision_score(y,p>=t,zero_division=0),t)))

def run(path):
    df=load(path); y=df.pop('Bankrupt?'); x=df
    a,b,ya,yb=train_test_split(x,y,test_size=.2,stratify=y,random_state=42)
    tr,va,yt,yv=train_test_split(a,ya,test_size=.25,stratify=ya,random_state=42)
    cols=tr.columns[tr.nunique()>1]; tr,va,b=[d[cols] for d in (tr,va,b)]
    models={'logistic':make_pipeline(StandardScaler(),LogisticRegression(max_iter=3000,random_state=42)), 'forest':RandomForestClassifier(n_estimators=150,min_samples_leaf=5,random_state=42,n_jobs=2), 'boosting':XGBClassifier(n_estimators=100,max_depth=3,learning_rate=.05,n_jobs=2,random_state=42)}
    out={'dataset_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),'split_sizes':[len(tr),len(va),len(b)],'target':'bankruptcy label; horizon unverified','constant_columns_removed':list(x.columns.difference(cols)),'models':{}}
    for name,m in models.items():
        m.fit(tr,yt); pv=m.predict_proba(va)[:,1]; t=threshold(yv,pv); pt=m.predict_proba(b)[:,1]
        out['models'][name]={'threshold':t,'validation':metrics(yv,pv,t),'test':metrics(yb,pt,t)}
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive');args=p.parse_args();print(json.dumps(run(args.archive),indent=2))
