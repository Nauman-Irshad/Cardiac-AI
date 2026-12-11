"""Notebook UI; only fictional inputs; no patient data or medical advice."""
from core import FEATURES, BIOMARKERS, demo_score
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFilter
import io

def synthetic_strip():
    im=Image.new('RGB',(520,210),'#dfe9ef'); d=ImageDraw.Draw(im)
    d.rounded_rectangle((35,40,485,170),radius=18,fill='white',outline='#73869b',width=2)
    d.rectangle((180,78,355,128),fill='#edf1f4',outline='#8496a3')
    for x in [220,270,320]: d.rectangle((x,84,x+7,122),fill='#a65270')
    d.text((180,60),'FICTIONAL TEST STRIP',fill='#334155'); d.text((45,180),'SIMULATION / NOT A MEDICAL DEVICE',fill='#334155')
    return im

def photo_quality(im):
    gray=np.array(im.convert('L'),dtype=float)
    if min(gray.shape)<80: return 'Image too small for this demo.'
    contrast=float(gray.std()); edge=float(np.abs(np.diff(gray,axis=0)).mean()+np.abs(np.diff(gray,axis=1)).mean())
    return f'Image size: {im.width} × {im.height}; grayscale contrast: {contrast:.1f}; edge activity: {edge:.2f}. Engineering metrics only — no assay reading or clinical pass/fail.'

def show_ui(model,train):
    import ipywidgets as w
    from IPython.display import display,clear_output,HTML
    from pathlib import Path
    try:
        from google.colab import output
        output.enable_custom_widget_manager()
    except ImportError: pass
    labels=['Age (years)','Sex (dataset encoding)','Systolic BP (mmHg)','Diastolic BP (mmHg)','BMI (kg/m²)','hs-cTnI (ng/L)','NT-proBNP (pg/mL)']
    defaults=[55,1,125,78,27,4,90]
    inputs=[]
    for c,label,val in zip(FEATURES,labels,defaults):
        if c=='sex': item=w.Dropdown(options=[('Female',0),('Male',1)],value=1,description=label)
        else: item=w.FloatText(value=float(np.clip(val,train[c].min(),train[c].max())),description=label)
        item.style.description_width='165px'; item.layout.width='345px'; inputs.append(item)
    upload=w.FileUpload(accept='image/*',multiple=False,description='Demo image only')
    photo_out=w.Output(); result=w.Output(); btn=w.Button(description='Run research demo',button_style='primary',icon='play'); photo_btn=w.Button(description='Inspect demo image',icon='image')
    def photo(_):
        with photo_out:
            clear_output(wait=True)
            try:
                im=synthetic_strip()
                if upload.value:
                    v=next(iter(upload.value.values())) if isinstance(upload.value,dict) else upload.value[0]
                    im=Image.open(io.BytesIO(bytes(v['content']))).convert('RGB')
                display(im.resize((390, max(1,int(390*im.height/im.width)))))
                print(photo_quality(im)); print('Enter fictional numeric biomarker values manually. Image is not used by classifier.')
            except Exception as e: print('Image error:',e)
    def run(_):
        with result:
            clear_output(wait=True)
            try:
                p,changes,band=demo_score([v.value for v in inputs],model,train)
                display(HTML(f'<div style="padding:16px;background:#eaf2ff;color:#15304b;border-radius:12px"><b>Research model score</b><h2>{p:.1%}</h2>Model-estimated probability of the historical dataset label, not acute injury or future risk.</div>'))
                print('±10% biomarker perturbation range:',f'{band[0]:.1%} – {band[1]:.1%}' if band else 'Unavailable outside training support')
                print('Sensitivity test only; not a confidence interval.')
                fig,ax=plt.subplots(figsize=(7,3)); s=changes.sort_values('score_difference'); ax.barh(s.feature,s.score_difference*100,color=['#0d9488' if v<0 else '#64748b' for v in s.score_difference]); ax.axvline(0,color='black',lw=.7); ax.set_xlabel('Score difference (percentage points) vs replacing one input with training median/mode'); fig.tight_layout(); plt.show(); plt.close(fig)
                print('Associational perturbation explanations; not causal or clinical recommendations.')
            except Exception as e: print('No score:',e)
    btn.on_click(run); photo_btn.on_click(photo)
    display(w.VBox([w.HTML('<h1 style="color:#178f99">CardioTwin Lab</h1><b>Independent research prototype • fictional inputs only</b><p>Clinical record + dual biomarker fusion. Not BM Diagnostics software. Not a medical device.</p>'),w.HTML('<h3>01 · Clinical record</h3>'),*inputs[:5],w.HTML('<h3>02 · Smartphone test workflow</h3><p>Optional fictional strip photo. No concentration extraction.</p>'),upload,photo_btn,photo_out,*inputs[5:],w.HTML('<h3>03 · Model output & explanation</h3>'),btn,result])); photo(None)

