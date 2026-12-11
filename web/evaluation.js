"use strict";
(function(){
 const E=window.CARDIOTWIN_EVAL||{}, rows=E.threshold_metrics||[], s=E.feature_summary||[], th=$("evalThreshold");
 const safe=(n,d=4)=>Number.isFinite(n)?n.toFixed(d):"—";
 const percent=n=>Number.isFinite(n)?(n*100).toFixed(2)+"%":"—";
 const selected=()=>rows.filter(r=>Math.abs(r.threshold-Number(th.value))<1e-9);
 function card(k,v,desc){const b=el("div");b.append(el("small","",k),el("strong","",v),el("small","",desc));return b}
 function render(){
  const t=Number(th.value);$("thresholdLabel").textContent=t.toFixed(2);
  const set=selected(), f=set.find(r=>r.model==="Fusion logistic"), rf=set.find(r=>r.model==="Fusion random forest");
  const c=$("runCards");c.replaceChildren(card("Fusion logistic AUROC",safe(log?.AUROC),"Discrimination"),card("Fusion logistic AUPRC",safe(log?.AUPRC),"Precision–recall"),card("Fusion logistic Brier",safe(log?.Brier),"Probability error"),card("95% AUROC interval",safe(log?.["AUROC CI low"],3)+"–"+safe(log?.["AUROC CI high"],3),"Bootstrap interval"),card("Accuracy",percent(f?.accuracy),"Fusion logistic · threshold "+t.toFixed(2)),card("F1 score",safe(f?.f1),"Fusion logistic"),card("Precision",percent(f?.precision),"Fusion logistic"),card("Recall / sensitivity",percent(f?.recall),"Fusion logistic"),card("Specificity",percent(f?.specificity),"Fusion logistic"),card("Balanced accuracy",percent(f?.balanced_accuracy),"Fusion logistic"),card("Random forest accuracy",percent(rf?.accuracy),"Same threshold and cohort"),card("Majority-class baseline",percent(3629/3898),"Always predicts negative"));
  const panel=$("confusionPanel");panel.replaceChildren();
  [f,rf].filter(Boolean).forEach(r=>{const box=el("div"),grid=el("div","confusion-grid");box.append(el("h3","",r.model+" confusion matrix"));[["True negative",r.tn],["False positive",r.fp],["False negative",r.fn],["True positive",r.tp]].forEach(([k,v])=>{const tile=el("div");tile.append(el("small","",k),el("strong","",String(v)));grid.append(tile)});box.append(grid);panel.append(box)});
  table("allMetrics",["Model","AUROC","95% CI","AUPRC","Brier","Accuracy","Balanced acc.","Precision","Recall","Specificity","F1","MCC","TN","FP","FN","TP"],R.map(r=>{const a=set.find(x=>x.model===r.model);return [r.model,safe(r.AUROC),safe(r["AUROC CI low"],3)+"–"+safe(r["AUROC CI high"],3),safe(r.AUPRC),safe(r.Brier),percent(a?.accuracy),percent(a?.balanced_accuracy),percent(a?.precision),percent(a?.recall),percent(a?.specificity),safe(a?.f1),safe(a?.mcc),a?.tn??"—",a?.fp??"—",a?.fn??"—",a?.tp??"—"]}));
  $("evalNote").textContent=f?"Threshold metrics calculated from the real held-out NHANES labels and model probabilities. No individual entered case has a known ground-truth label.":"Threshold metrics are not yet exported; no accuracy, F1 or confusion counts are estimated or fabricated.";
 }
 th.addEventListener("change",render);$("form").addEventListener("submit",()=>{$("runStatus").textContent=$("score").textContent==="—"?"Case invalid · fixed study results":"Case score updated · fixed study results";render()});
 const fallback=[["Age",49.462343,18.866487,20,48,85],["Sex (0/1)",.480886,.499656,0,0,1],["Systolic BP",126.103495,21.051161,72.666667,122,252],["Diastolic BP",70.352609,14.109105,5.397605346934028e-79,71.333333,132],["BMI",28.263992,6.036256,14.42,27.4,66.44],["hs-cTnI",3.809474,17.228028,5.397605346934028e-79,1.9,1033.8],["NT-proBNP",175.449691,900.602485,3.54,50.25,35000]];
 table("featureSummary",["Feature","Mean","Std. dev.","Minimum","Median","Maximum"],(s.length?s.map(r=>[names[r.feature]||r.feature,r.mean,r.std,r.min,r["50%"],r.max]):fallback).map(r=>[r[0],...r.slice(1).map(x=>Math.abs(x)>0&&Math.abs(x)<.0001?x.toExponential(2):safe(x,2))]));
 render();
})();