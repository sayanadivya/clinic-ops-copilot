const DOCS=[
 {t:"Human approval",x:"Nothing is sent or exported until a human approves it. Every action is audit logged."},
 {t:"Synthetic data",x:"Demo uses synthetic data only. No real patients, customers, or employer data."},
 {t:"Access",x:"Best for a small team: web app plus SSO sign-in plus inbox or requirement connect."},
 {t:"Quality",x:"Coverage and evidence are shown per item so a reviewer can check before approving."},
 {t:"Uploads",x:"Clinic messages come from the connected inbox. Supporting documents can be attached as PDF or images for evidence."},
 {t:"Database",x:"Questions are not saved in the database yet. This is a prototype; saving to Supabase is a next step."},
 {t:"Exports",x:"Approved cases export to CSV, Jira, Azure, Selenium .NET, or Playwright YAML scripts."}];
export async function onRequestPost({request,env}){
 const {q=""}=await request.json().catch(()=>({}));
 const words=q.toLowerCase().split(/\W+/).filter(Boolean);
 const hits=DOCS.map(d=>({d,s:words.filter(w=>(d.t+" "+d.x).toLowerCase().includes(w)).length})).sort((a,b)=>b.s-a.s).filter(h=>h.s>0).slice(0,1);
 let answer=hits[0].s?hits.map(h=>h.d.x).join(" "):"That is not built yet — this is a prototype, and the docs do not cover it yet. Try asking about approval, access, synthetic data, or quality.";
 if(env.GROQ_API_KEY){try{const r=await fetch("https://api.groq.com/openai/v1/chat/completions",{method:"POST",headers:{Authorization:"Bearer "+env.GROQ_API_KEY,"Content-Type":"application/json"},body:JSON.stringify({model:"llama-3.1-8b-instant",messages:[{role:"system",content:"Answer only from context, cite titles."},{role:"user",content:"Context:\n"+hits.map(h=>h.d.t+": "+h.d.x).join("\n")+"\nQuestion: "+q}]})});const j=await r.json();answer=j.choices?.[0]?.message?.content||answer;}catch(e){}}
 return Response.json({answer,sources:hits.map(h=>h.d.t)});}
