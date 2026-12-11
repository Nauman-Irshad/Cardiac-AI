"use strict";
// Real model and validation functions are defined in app.js. This module only
// renders fictional input scenarios and genuine aggregate study statistics.
(function(){
 const byId=id=>document.getElementById(id);
 const fmt=x=>Number(x.toPrecision(5)).toLocaleString("en-US",{maximumFractionDigits:5});
 const pct2=x=>(x*100).toFixed(2)+"%";
 const read=()=>order.map(k=>byId(k).value.trim()===""?NaN:Number(byId(k).value));
 const setText=(id,t)=>{byId(id).textContent=t};
 const svg=byId("scenarioChart"), NS="http://www.w3.org/2000/svg";
 function node(tag,attrs,text){const e=document.createElementNS(NS,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,String(v)));if(text!==undefined)e.textContent=text;return e}
 function invalid(){["liveA","liveB","liveScore","referenceScore","deltaScore"].forEach(id=>setText(id,"—"));["stripA","stripB"].forEach(id=>byId(id).setAttribute("opacity",".14"));svg.replaceChildren();setText("scenarioNote","Enter valid inputs within the observed training ranges.");}
 function render(){
   if(!M){invalid();return}
   try {
      const v=read();validate(v);const multiplier=Number(byId("bias").value)/100,x=adjusted(v,multiplier);validate(x);
      const p=predict(x), ref=predict(order.map(k=>M.reference[k]));
      setText("liveA",fmt(x[5]));setText("liveB",fmt(x[6]));setText("liveScore",pct2(p));
      setText("referenceScore",pct2(ref));setText("deltaScore",(p>=ref?"+":"")+((p-ref)*100).toFixed(2)+" pp");
      ["stripA","stripB"].forEach((id,i)=>{const max=M.bounds[order[i+5]][1];const op=.14+.81*Math.min(1,Math.log1p(x[i+5])/Math.log1p(max));byId(id).setAttribute("opacity",String(op))});
      const series=[];
      for(let i=90;i<=110;i++){try{const xx=adjusted(v,i/100);validate(xx);series.push({i,p:predict(xx)})}catch{}}
      svg.replaceChildren(); if(!series.length){setText("scenarioNote","No valid sensitivity scenarios in this range.");return}
      const mn=Math.max(0,Math.min(...series.map(q=>q.p))-.002),mx=Math.min(1,Math.max(...series.map(q=>q.p))+.002);
      const X=i=>42+(i-90)/20*266,Y=y=>89-(y-mn)/Math.max(mx-mn,.000001)*66;
      [mn,(mn+mx)/2,mx].forEach(y=>{svg.append(node("line",{x1:42,y1:Y(y),x2:308,y2:Y(y),stroke:"#dde7ec"}),node("text",{x:4,y:Y(y)+3},(100*y).toFixed(2)+"%"))});
      [90,100,110].forEach(i=>svg.append(node("text",{x:X(i),y:108,"text-anchor":"middle"},i+"%")));
      svg.append(node("polyline",{points:series.map(q=>X(q.i)+","+Y(q.p)).join(" "),fill:"none",stroke:"#087f81","stroke-width":2.6,"stroke-linecap":"round","stroke-linejoin":"round"}));
      const current=Number(byId("bias").value);svg.append(node("line",{x1:X(current),x2:X(current),y1:16,y2:90,stroke:"#8aa4b0","stroke-dasharray":"3 3"}),node("circle",{cx:X(current),cy:Y(p),r:5,fill:"#087f81",stroke:"white","stroke-width":2}));
      setText("scenarioNote","Model response to measurement variation; local vertical scale. "+series.length+" valid scenarios. Not a confidence interval.");
   }catch(e){invalid()}
 }
 const bound=(k,n)=>Math.max(M.bounds[k][0],Math.min(M.bounds[k][1],n));
 function example(kind){if(!M)return;const v={...M.reference};if(kind==="compare"){v.hs_ctni=bound("hs_ctni",v.hs_ctni*4);v.nt_probnp=bound("nt_probnp",v.nt_probnp*4)}if(kind==="clinical"){v.age=bound("age",v.age+20);v.sbp=bound("sbp",v.sbp+15)}order.forEach(k=>byId(k).value=v[k]);byId("bias").value=100;byId("biasValue").textContent="100%";compute();render();}
 byId("caseButtons").querySelectorAll("button").forEach(b=>{b.disabled=!M;b.addEventListener("click",()=>example(b.dataset.case))});
 byId("form").addEventListener("input",render);byId("form").addEventListener("submit",render);byId("reset").addEventListener("click",render);
 const all={size:C.reduce((s,r)=>s+r.size,0),sum:C.reduce((s,r)=>s+r.sum,0)};
 function cohort(c){const row=c==="all"?all:C.find(r=>String(r.cycle)===c);if(!row)return;setText("cycleN",row.size.toLocaleString());setText("cyclePos",row.sum.toLocaleString());setText("cyclePrev",pct2(row.sum/row.size));byId("cycleFill").style.width=(row.sum/row.size*100)+"%";setText("cycleNote",(c==="all"?"All three survey cycles.":c==="2003"?"Temporal holdout cohort.":"Development cohort.")+" Positive label = self-reported prior heart attack or congestive heart failure.");}
 [["all","All cycles"],...C.map(r=>[String(r.cycle),r.cycle+"–"+(r.cycle+1)])].forEach(([id,label])=>{const b=document.createElement("button");b.type="button";b.textContent=label;b.setAttribute("aria-pressed",String(id==="all"));b.addEventListener("click",()=>{byId("cycleTabs").querySelectorAll("button").forEach(e=>e.setAttribute("aria-pressed",String(e===b)));cohort(id)});byId("cycleTabs").append(b)});
 cohort("all");render();
})();