"""Export the calibrated, real-data fusion logistic model for browser inference.

No individual survey rows or patient data are exported. The output contains
model parameters, aggregate metrics, and observed training limits/references.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.special import expit
from core import load_data, train_models, FEATURES

root = Path(__file__).resolve().parent
d = load_data(str(root / "data/raw"))
train, test, fitted, probs, results = train_models(d)
model = fitted["Fusion logistic"][0]
members = []
for member in model.calibrated_classifiers_:
    pipe = getattr(member, "estimator", None)
    if pipe is None:
        pipe = member.base_estimator
    scaler = pipe.named_steps["standardscaler"]
    lr = pipe.named_steps["logisticregression"]
    calibration = member.calibrators[0]
    members.append(dict(mean=scaler.mean_.tolist(), scale=scaler.scale_.tolist(),
                        coef=lr.coef_[0].tolist(), intercept=float(lr.intercept_[0]),
                        a=float(calibration.a_), b=float(calibration.b_)))
# Verify independent inference against sklearn on the complete temporal holdout.
X = test[FEATURES].to_numpy(dtype=float).copy()
X[:, -2:] = np.log1p(np.maximum(X[:, -2:], 0))
p = np.mean([expit(-(m["a"] * (((X-m["mean"])/m["scale"]) @ np.array(m["coef"]) + m["intercept"]) + m["b"])) for m in members], axis=0)
err = float(np.max(np.abs(p-probs["Fusion logistic"])))
assert err < 1e-9, f"Browser formula parity failed: {err}"
payload = {}
for name in ("model_comparison", "cohort_summary", "robustness", "subgroups"):
    payload[name] = json.loads(pd.read_csv(root / "outputs" / f"{name}.csv").to_json(orient="records"))
# Guard against stale metrics: exported model must match the verified output.
expected = next(r for r in payload["model_comparison"] if r["model"] == "Fusion logistic")
actual = results.loc[results.model == "Fusion logistic"].iloc[0]
for metric in ("AUROC","AUPRC","Brier"):
    assert abs(float(actual[metric])-expected[metric]) < 1e-6, f"Stale {metric} output"
ref = train[FEATURES].median().to_dict()
ref["sex"] = int(train.sex.mode().iloc[0])
payload["model"] = dict(members=members, features=FEATURES, reference=ref,
                        bounds={c:[float(train[c].min()),float(train[c].max())] for c in FEATURES},
                        parity_max_error=err, training_rows=len(train), test_rows=len(test),
                        provenance="CDC NHANES 1999–2004; real data; prior self-reported cardiac history")
(root/"web").mkdir(exist_ok=True)
(root/"web/model-data.js").write_text("window.CARDIOTWIN_DATA = " + json.dumps(payload, allow_nan=False) + ";\n",encoding="utf-8")
print(f"Exported {len(members)} calibrated estimators; checked {len(test)} real test rows; max probability error={err:.3g}")
