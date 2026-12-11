from core import *
from ui import synthetic_strip,photo_quality
import nbformat
from pathlib import Path

d=synthetic_fixture(); train,test,models,probs,results=train_models(d)
assert len(results)==6 and results.AUROC.between(0,1).all()
model=models['Fusion logistic'][0]; row=train[FEATURES].iloc[0].tolist()
p,ex,band=demo_score(row,model,train)
assert 0<=p<=1 and len(ex)==7
assert 'Engineering metrics only' in photo_quality(synthetic_strip())
nb=nbformat.read(Path(__file__).with_name('CardioTwin_Lab.ipynb'),as_version=4); nbformat.validate(nb)
for cell in nb.cells:
    if cell.cell_type=='code' and not cell.source.startswith('%'): compile(cell.source,'notebook','exec')
print('PASS: synthetic-only software smoke test; no clinical performance measured.')
