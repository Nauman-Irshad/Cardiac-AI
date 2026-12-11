"""Compute threshold-based evaluation from original CDC survey data; export aggregate outputs only."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, matthews_corrcoef
from core import load_data, train_models, LABEL, FEATURES

root = Path(__file__).resolve().parent
data = load_data(str(root / "data/raw"))
train, test, models, probs, summary = train_models(data)
assert len(train)==7481 and len(test)==3898 and int(test[LABEL].sum())==269
expected = pd.read_csv(root/"outputs/model_comparison.csv").set_index("model")
for _, row in summary.iterrows():
    for key in ("AUROC","AUPRC","Brier"):
        assert abs(float(row[key])-float(expected.loc[row["model"],key]))<1e-6, "Model does not match saved study"
y = test[LABEL].to_numpy()
rows=[]
for name,p in probs.items():
    for t in (.1,.2,.3,.5):
        pred=(p>=t).astype(int)
        tn,fp,fn,tp=map(int,confusion_matrix(y,pred,labels=[0,1]).ravel())
        rows.append(dict(model=name,threshold=t,accuracy=accuracy_score(y,pred),
          balanced_accuracy=balanced_accuracy_score(y,pred),precision=precision_score(y,pred,zero_division=0),
          recall=recall_score(y,pred,zero_division=0),specificity=tn/(tn+fp),f1=f1_score(y,pred,zero_division=0),
          mcc=matthews_corrcoef(y,pred),tn=tn,fp=fp,fn=fn,tp=tp))
df=pd.DataFrame(rows)
features=data[FEATURES].describe().T.rename_axis("feature").reset_index()
df.to_csv(root/"outputs/threshold_metrics.csv",index=False)
features.to_csv(root/"outputs/feature_summary.csv",index=False)
payload={"threshold_metrics":json.loads(df.to_json(orient="records",double_precision=12)),
"feature_summary":json.loads(features.to_json(orient="records",double_precision=12)),
"test_n":len(test),"test_positive":int(y.sum()),"source":"Real CDC NHANES 2003–2004 temporal test set"}
(root/"web/evaluation-data.js").write_text("window.CARDIOTWIN_EVAL = "+json.dumps(payload,allow_nan=False)+";\n",encoding="utf-8")
print(df[df.threshold==.5].to_string(index=False))
