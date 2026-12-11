"""Independent research demo; not for medical decisions."""
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, FunctionTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, confusion_matrix, accuracy_score
from sklearn.model_selection import StratifiedKFold

BASE = ['age','sex','sbp','dbp','bmi']
BIOMARKERS = ['hs_ctni','nt_probnp']
FEATURES = BASE + BIOMARKERS
SOURCE = 'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt'
CYCLES = [(1999,''),(2001,'_B'),(2003,'_C')]
LABEL = 'prior_cardiac_history'

def download_xpt(year, name, cache='data/raw'):
    path = Path(cache)/f'{name}.xpt'; path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        urls = [SOURCE.format(year=year,name=name), f'https://wwwn.cdc.gov/Nchs/Nhanes/{year}-{year+1}/{name}.XPT']
        errors=[]
        for url in urls:
            try:
                r=requests.get(url, timeout=90); r.raise_for_status()
                if not r.content.startswith(b'HEADER RECORD'): raise ValueError('Not SAS transport data')
                path.write_bytes(r.content); break
            except Exception as exc: errors.append(f'{url}: {exc}')
        else: raise RuntimeError('Download failed. Download XPT manually from CDC and place in '+str(path)+'\n'+'\n'.join(errors))
    return pd.read_sas(path,format='xport',encoding='utf-8')

def load_data(cache='data/raw'):
    cycles=[]
    for year,suffix in CYCLES:
        def get(name, cols): return download_xpt(year,name+suffix,cache)[cols].copy()
        demo=get('DEMO',['SEQN','RIDAGEYR','RIAGENDR'])
        mcq=get('MCQ',['SEQN','MCQ160B','MCQ160E'])
        bpx=download_xpt(year,'BPX'+suffix,cache)
        for prefix,out in [('BPXSY','sbp'),('BPXDI','dbp')]:
            cols=[c for c in bpx.columns if c in [prefix+str(i) for i in range(1,5)]]
            bpx[out]=bpx[cols].where(bpx[cols]>0).mean(axis=1)
        bmx=get('BMX',['SEQN','BMXBMI'])
        part=demo.merge(mcq,on='SEQN',validate='one_to_one').merge(bpx[['SEQN','sbp','dbp']],on='SEQN',how='left',validate='one_to_one').merge(bmx,on='SEQN',how='left',validate='one_to_one')
        part['cycle']=year; cycles.append(part)
    d=pd.concat(cycles,ignore_index=True)
    t=download_xpt(1999,'SSTROP_A',cache)[['SEQN','SSTNIA']]
    n=download_xpt(1999,'SSBNP_A',cache)[['SEQN','SSBNP']]
    d=d.merge(t,on='SEQN',how='left',validate='one_to_one').merge(n,on='SEQN',how='left',validate='one_to_one')
    d=d.rename(columns={'RIDAGEYR':'age','RIAGENDR':'sex','BMXBMI':'bmi','SSTNIA':'hs_ctni','SSBNP':'nt_probnp'})
    d=d[(d.age>=20)&d.sex.isin([1,2])&d.MCQ160B.isin([1,2])&d.MCQ160E.isin([1,2])].copy()
    d[LABEL]=((d.MCQ160B==1)|(d.MCQ160E==1)).astype(int)
    d['sex']=d.sex.map({1:1,2:0})
    for c in BIOMARKERS: d.loc[d[c]<0,c]=np.nan
    # Complete cases permit same-cohort comparisons; selection bias is reported.
    d=d[['SEQN','cycle',*FEATURES,LABEL]].dropna().reset_index(drop=True)
    assert d.SEQN.is_unique and set(d[LABEL])=={0,1}
    return d

def transform(x):
    a=np.array(x,dtype=float,copy=True)
    if a.shape[1]==7: a[:,-2:]=np.log1p(np.maximum(a[:,-2:],0))
    elif a.shape[1]==6: a[:,-1:]=np.log1p(np.maximum(a[:,-1:],0))
    elif a.shape[1]==2: a[:,:]=np.log1p(np.maximum(a,0))
    return a

def logistic(): return make_pipeline(SimpleImputer(strategy='median'),FunctionTransformer(transform),StandardScaler(),LogisticRegression(max_iter=2000))
def forest(): return make_pipeline(SimpleImputer(strategy='median'),RandomForestClassifier(n_estimators=180,min_samples_leaf=12,random_state=42,n_jobs=-1))

def train_models(d):
    train=d[d.cycle.isin([1999,2001])].copy(); test=d[d.cycle==2003].copy()
    assert set(train[LABEL])==set(test[LABEL])=={0,1}
    specs={'Clinical only':(BASE,logistic()), 'Biomarkers only':(BIOMARKERS,logistic()), 'Clinical + hs-cTnI':(BASE+['hs_ctni'],logistic()), 'Clinical + NT-proBNP':(BASE+['nt_probnp'],logistic()), 'Fusion logistic':(FEATURES,logistic()), 'Fusion random forest':(FEATURES,forest())}
    fitted={}; probs={}; rows=[]
    for name,(cols,est) in specs.items():
        model=CalibratedClassifierCV(est,method='sigmoid',cv=StratifiedKFold(3,shuffle=True,random_state=42))
        model.fit(train[cols],train[LABEL]); p=model.predict_proba(test[cols])[:,1]
        fitted[name]=(model,cols); probs[name]=p
        rows.append({'model':name,**metrics(test[LABEL],p)})
    return train,test,fitted,probs,pd.DataFrame(rows)

def metrics(y,p):
    return {'AUROC':roc_auc_score(y,p),'AUPRC':average_precision_score(y,p),'Brier':brier_score_loss(y,p)}

def bootstrap_auc(y,p,n=400):
    y=np.asarray(y); p=np.asarray(p); rng=np.random.default_rng(42); scores=[]
    for _ in range(n):
        i=rng.integers(0,len(y),len(y))
        if len(np.unique(y[i]))==2: scores.append(roc_auc_score(y[i],p[i]))
    return np.quantile(scores,[.025,.975])

def demo_score(values, model, train):
    row=pd.DataFrame([values],columns=FEATURES,dtype=float)
    if not np.isfinite(row.to_numpy()).all(): raise ValueError('All seven fields must contain finite values.')
    if row.sex.iloc[0] not in (0,1): raise ValueError('Invalid encoded sex.')
    for c in FEATURES:
        if not train[c].min()<=row[c].iloc[0]<=train[c].max(): raise ValueError(f'{c}: outside observed training range; no score shown.')
    p=float(model.predict_proba(row)[0,1]); ref=train[FEATURES].median().to_dict(); ref['sex']=int(train.sex.mode().iloc[0])
    changes=[]
    for c in FEATURES:
        alt=row.copy(); alt[c]=ref[c]
        changes.append((c,p-float(model.predict_proba(alt)[0,1])))
    changes=pd.DataFrame(changes,columns=['feature','score_difference']).sort_values('score_difference',key=abs,ascending=False)
    variants=[]
    for f in [.9,1.1]:
        alt=row.copy(); alt[BIOMARKERS]*=f
        if all(train[c].min()<=alt[c].iloc[0]<=train[c].max() for c in BIOMARKERS): variants.append(float(model.predict_proba(alt)[0,1]))
    return p,changes,(min([p,*variants]),max([p,*variants])) if len(variants)==2 else None

# An explicit synthetic fixture for software tests only; never use for research results.
def synthetic_fixture(n=600):
    rng=np.random.default_rng(51)
    d=pd.DataFrame({'SEQN':np.arange(n),'cycle':np.resize([1999,2001,2003],n),'age':rng.integers(20,85,n),'sex':rng.integers(0,2,n),'sbp':rng.normal(130,15,n),'dbp':rng.normal(77,8,n),'bmi':rng.normal(27,4,n),'hs_ctni':rng.lognormal(1,1,n),'nt_probnp':rng.lognormal(4,1,n)})
    z=-2+.035*(d.age-40)+.35*np.log1p(d.hs_ctni)+.2*np.log1p(d.nt_probnp)
    d[LABEL]=rng.binomial(1,1/(1+np.exp(-z)))
    return d

