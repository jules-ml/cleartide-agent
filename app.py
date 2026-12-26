# ClearTide recruiting walkthrough. Synthetic data only, no outbound integrations.
import streamlit as st

st.set_page_config(page_title="ClearTide | Legal Recruiting", page_icon="🌊", layout="wide")
st.html('''<style>
[data-testid=stHeader], [data-testid=stToolbar], #MainMenu, footer {display:none}
[data-testid=stMainBlockContainer]{padding:0!important;max-width:100%!important}
[data-testid=stAppViewContainer]{background:#f6f6f1}
</style>''')

CSS = r'''*{box-sizing:border-box}
:host,body{margin:0;background:#f6f6f1}
#ct{--ink:#102e39;--muted:#49616b;--gold:#efc485;--teal:#066458;--line:#d4dedb;--navy:#0b2c39;color:var(--ink);font:18px/1.48 "Aptos","Segoe UI",Arial,sans-serif;background:#f6f6f1;min-height:100vh;text-align:left;color-scheme:light}
button,input,textarea,select{font:inherit;color:inherit;letter-spacing:normal}
button,select,summary,input[type=checkbox],input[type=range]{cursor:pointer}
button{background:none;border:none;padding:0;font-weight:600;display:inline-flex;justify-content:center;align-items:center;gap:9px;line-height:1.25}
button:disabled{cursor:default;opacity:.5}
button:not(:disabled):hover{color:var(--teal);text-decoration:underline;text-underline-offset:4px}
button:focus-visible,summary:focus-visible,input:focus,textarea:focus,select:focus{outline:3px solid #c99040;outline-offset:2px}
input:not([type=checkbox],[type=range]),select,textarea{width:100%;border:1px solid #afbfbe;background:#fff;border-radius:8px;min-height:51px;padding:10px 13px;margin:0;display:block}
select{padding-right:24px}textarea{resize:vertical;line-height:1.5}
input[type=checkbox]{width:23px;height:23px;accent-color:var(--teal);flex-shrink:0}
input[type=range]{width:100%;accent-color:var(--teal)}
svg{vertical-align:middle;flex-shrink:0}
.wrap{width:min(1150px,92%);margin:auto}
.flex,.between,.logo,.stamp,.badge,.safe,.person,.steps,.actions{display:flex;align-items:center;gap:12px}
.between{justify-content:space-between}
.banner{background:linear-gradient(110deg,#092936 20%,#103746 72%,#11505b);color:white;overflow:hidden}
.top{height:74px;border-bottom:1px solid #ffffff2a;position:relative;z-index:1}
.logo{font: bold 27px Georgia,serif;letter-spacing:-.8px;gap:9px}
.logo span{font:16px Arial,sans-serif;letter-spacing:.1px;padding:3px 0 3px 18px;border-left:1px solid #ffffff45;color:#c7dbde;margin-left:10px}
.stamp{font-size:13px;letter-spacing:1.35px;text-transform:uppercase;font-weight:700;color:#ffe0ad;gap:8px}
.stamp:before{content:'';background:#eabf7a;width:8px;height:8px;border-radius:50%}
.hero{position:relative;isolation:isolate;padding:36px 0 42px}
.scene{position:absolute;z-index:-1;bottom:0;right:-8%;height:100%;width:64%;pointer-events:none;mask-image:linear-gradient(90deg,transparent 0%,black 29%)}
h1,h2,h3,p{margin:0}
h1,h2,h3,.num{font-family:Georgia,"Times New Roman",serif;font-weight:400;line-height:1.13;letter-spacing:-.7px}
h1{font-size:clamp(36px,4.1vw,56px);letter-spacing:-1.8px;margin:0 0 13px}
h2{font-size:clamp(29px,2.5vw,37px);margin-bottom:8px}
h3{font-size:26px;letter-spacing:-.3px}
.hero p{color:#d3e6e6;font-size:19px}
.hero b{color:#ffda9b;font-weight:500}
.steps{background:#fff;border-bottom:1px solid var(--line)}
.steps .wrap{display:flex}
.steps button{flex:1;min-height:73px;border-bottom:4px solid transparent;padding:4px 3px 0;color:#536872}
.steps button.on{color:#075e54;border-color:#07695b}
.steps button:disabled{opacity:.8}
.step,.avatar,.seal{border-radius:100%;display:inline-grid;place-items:center;flex-shrink:0}
.step{font-size:16px;width:32px;height:32px;border:1px solid #bdcbc9}
.on .step,.done .step{color:white;background:var(--teal);border:0}
main{padding:30px 0 0}
.grid{display:grid;grid-template-columns:minmax(0,1.82fr) minmax(305px,1fr);gap:24px;align-items:start}
.paper{background:white;border:1px solid var(--line);border-radius:15px;padding:30px;box-shadow:0 3px 8px #12343705;min-width:0}
.eyebrow,.tag{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:1.6px;color:var(--teal);margin-bottom:10px}
.tag{color:#8a6028;letter-spacing:1px;margin:0}
p{color:var(--muted)}
.fields{display:grid;grid-template-columns:1fr 1fr;gap:19px 20px;margin:23px 0}
.fields>*{min-width:0}
.full{grid-column:1/-1}
label>span,.label{display:block;font-weight:600;font-size:17px;margin-bottom:6px}
small,.small{font-size:15px;color:var(--muted);font-weight:400}
.btn,.main,.minor{font-size:18px;border:1px solid #b5c6c2;border-radius:8px;padding:13px 20px;background:#fff;min-height:51px}
.main{background:var(--teal);color:white;border-color:var(--teal)}
.main:not(:disabled):hover{background:#084e47;color:white;text-decoration:none}
.btn:not(:disabled):hover,.minor:hover{background:#f3f8f6;text-decoration:none}
.actions{flex-wrap:wrap;margin-top:22px}
.actions .main{margin-left:auto}
.minor{font-size:16px;min-height:42px;padding:9px 14px}
.safe{background:#e8f2ec;color:#125646;padding:15px 18px;border-radius:10px;font-size:16px;line-height:1.4}
.safe strong{display:block;font-size:18px}
.preview{background:#f0f5f1;border:1px solid #cbded4}
.preview .eyebrow{display:flex;align-items:center;gap:9px}
.num{font-size:58px;color:#075e54;letter-spacing:-2px}
.person{padding:16px 0;border-bottom:1px solid #cedbd6;line-height:1.35}
.person:last-child{border:0}
.avatar{width:45px;height:45px;background:#d6e8df;color:#104e45;font:18px Georgia,serif}
.person:nth-child(even) .avatar,.row:nth-child(even) .avatar{color:#74521c;background:#f4e7cf}
.person small,.row small{display:block;margin-top:3px}
.rule{border-top:1px solid var(--line);margin:22px 0}
footer{padding:22px 0 36px;color:#566d72;font-size:15px}
footer button{min-height:40px}
.listtop{margin:0 0 20px;flex-wrap:wrap}
.bar{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;background:#f3f7f5;padding:15px 18px;border:1px solid var(--line);border-radius:10px;margin:20px 0 5px}
.row{display:grid;grid-template-columns:32px minmax(200px,1.15fr) 1fr 1.2fr .95fr;gap:16px;align-items:center;line-height:1.35;padding:20px 12px;border-bottom:1px solid var(--line);cursor:pointer;overflow-wrap:anywhere}
.row:has(:checked){background:#edf6f1}
.row:hover{background:#f7f9f8}
.row>div{min-width:0}
.badge{display:inline-flex;gap:6px;font-weight:600;color:#855412;font-size:15px}
.green{color:var(--teal)}
.stack{display:grid;gap:16px;min-width:0}
.pick{width:100%;justify-content:flex-start;border-bottom:1px solid var(--line);padding:16px 9px;text-align:left;font-size:17px}
.pick.active{background:#eaf3ee;border-left:4px solid var(--teal)}
.pick small{display:block;margin-top:4px}
.pick:last-child{border-bottom:0}
.message{white-space:pre-wrap;overflow-wrap:anywhere;background:#f7f8f5;border-radius:10px;padding:20px;margin-top:12px;line-height:1.55}
.note{font-size:16px;color:#7c551e;background:#fff5e2;border-radius:9px;padding:12px 16px}
details{margin:16px 0;overflow-wrap:anywhere}
summary{font-weight:600}
details p{margin-top:10px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:22px 0}
.stat{padding:15px;border:1px solid var(--line);border-radius:10px}
.stat .num{font-size:36px}
.stat input[type=number]{min-height:32px!important;padding:2px 5px!important;font-size:24px!important}
.log{padding:12px 0;border-bottom:1px solid var(--line);font-size:16px}
dialog{width:min(500px,95%);border:1px solid var(--line);padding:28px;border-radius:16px;color:var(--ink);background:white;margin:auto}
dialog::backdrop{background:#07202bd1}
@media(max-width:1000px){
.grid{gap:16px;grid-template-columns:minmax(0,1.55fr) minmax(260px,1fr)}
.paper{padding:22px}
.scene{right:-16%}
.hero p{max-width:54%}
.row{grid-template-columns:26px 1.2fr 1fr 1.2fr}
.row>div:last-child{grid-column:2/-1;display:flex;gap:8px;flex-wrap:wrap}
.stats{grid-template-columns:1fr 1fr}}
@media(max-width:800px){
.grid{grid-template-columns:minmax(0,1fr)}
.scene{right:-20%;width:78%;opacity:.7;mask-image:linear-gradient(90deg,transparent 5%,black 65%)}
.hero h1,.hero p{max-width:60%}
.steps button{font-size:15px;gap:6px}
.logo span{display:none}
.listtop .actions{margin:0}
.drafts aside{order:-1;padding:14px}
.drafts .choices{display:flex;overflow:auto;gap:6px}
.pick{min-width:192px;border:0;border-radius:8px}
.pick .avatar{display:none}
aside .rule{margin:12px 0}
}
@media(max-width:600px){
#ct{font-size:17px}
.wrap{width:93%}
.top{height:57px}
.stamp{font-size:11px;letter-spacing:1px}
.logo{font-size:22px}
.hero{padding:19px 0 23px}
.hero h1{font-size:32px;letter-spacing:-.8px;max-width:75%;margin-bottom:8px}
.hero p{font-size:16px;max-width:74%;line-height:1.35}
.scene{width:95%;right:-39%;mask-image:linear-gradient(90deg,transparent 22%,black 57%);opacity:.7}
.steps button{flex-direction:column;min-height:69px;font-size:14px;gap:4px}
.step{width:25px;height:25px;font-size:14px}
.long{display:none}
main{padding-top:16px}
.paper{padding:18px;border-radius:11px}
.fields{grid-template-columns:1fr;gap:12px;margin:17px 0}
label>span{font-size:16px}
.btn,.main{padding:12px;font-size:17px}
.actions .main,.actions .btn{flex:1 1 auto}
.actions{gap:9px;margin-top:16px}
.row{grid-template-columns:28px 1fr;padding:16px 5px;gap:8px}
.row>div{grid-column:2}
.row .avatar{display:none}
.row small{display:inline}
.row small:before{content:' · '}
.row>div:last-child{display:block}
.row>div:last-child small{display:block}
.row>div:last-child small:before{content:''}
.bar{padding:10px}
footer{align-items:flex-start!important}
footer button{flex-shrink:0}
.stats{gap:7px}
.stat{padding:10px}
.eyebrow{font-size:12px}
.safe{padding:12px}
.safe svg{width:26px}
}
.stats{grid-template-columns:repeat(2,minmax(0,1fr))}
.badge+small{margin-left:7px}
.row .badge+small{margin-left:0}
.lesson{padding:17px 24px;margin:20px 0 0}
.lesson summary{color:var(--teal)}
.lesson textarea{margin:15px 0;font-size:17px;line-height:1.45;background:#f8faf8}
@media(max-width:800px){.drafts aside .safe{display:none}.drafts aside .actions{margin-top:12px}}
@media(max-width:600px){.hero h1{max-width:245px}.hero p{max-width:230px}.scene{right:-26%;width:93%;mask-image:linear-gradient(90deg,transparent 26%,black 69%)}.lesson{padding:15px}.actions .main{flex-basis:100%}.row .badge+small{margin-left:5px}.bar{justify-content:center}.bar .main{width:100%}}
@media(max-width:600px){.scene{right:-16%;opacity:.88;mask-image:linear-gradient(90deg,transparent 30%,black 65%)}.hero p{max-width:245px}.hero b{font-size:15px}}
'''
JS = r'''export default function clearTide({parentElement,data,setStateValue}){
const root=parentElement.querySelector('#ct');
if(root.cleartide)return;
root.cleartide=true;
const $=sel=>root.querySelector(sel), all=sel=>[...root.querySelectorAll(sel)];
const e=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const icons={
right:'M5 12h14m-6-6 6 6-6 6',left:'M19 12H5m6-6-6 6 6 6',check:'m4 12 5 5L20 6',
shield:'M12 2 3 6v5c0 5 4 9 9 11 5-2 9-6 9-11V6Z M8 12l3 3 5-6',
undo:'M3 3v6h6M3 9a9 9 0 1 1 0 7',download:'M12 3v13m-5-5 5 5 5-5M4 16v5h16v-5',
search:'M18 10a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0Zm-2 6 5 5',
lock:'M5 10h14v11H5zM8 10V7a4 4 0 0 1 8 0v3m-4 5v2',
clock:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM12 7v5l3 2',
people:'M14 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0ZM2 21v-2a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v2M17 4q6 3 0 7m2 3q4 2 3 7'
};
function icon(n,size=21){return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${icons[n]}"/></svg>`}
const logo=`<svg width="39" height="37" viewBox="0 0 40 38" fill="none" aria-hidden="true">${[0,1,2].map(i=>`<path d="M2 ${17+i*7} C16 ${17+i*7} 15 ${3+i*7} 36 ${6+i*7} C26 ${7+i*7} 23 ${23+i*7} 2 ${17+i*7}Z" fill="${['#f5ca88','#8fd4c8','#fff'][i]}"/>`).join('')}</svg>`;
function coast(){
let r=803;
function rand(){r=r*16807%2147483647;return r/2147483647}
let s=`<svg class="scene" viewBox="0 0 670 205" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="sun" x2="0%" y2="100%"><stop stop-color="#ffdf99"/><stop offset="1" stop-color="#f2aa6a"/></linearGradient>
<radialGradient id="sky"><stop stop-color="#e3b779" stop-opacity=".31"/><stop offset="1" stop-color="#f2b378" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="430" cy="118" rx="217" ry="132" fill="url(#sky)"/>
<circle cx="433" cy="106" r="53" fill="url(#sun)"/>`;
for(let i=0;i<22;i++){let x=220+rand()*380,y=60+rand()*70;s+=`<path d="M${x} ${y}h${rand()*113}" stroke="#ffdfa2" opacity=".35"/>`}
for(let layer=0;layer<2;layer++){
for(let x=30;x<690;){
let w=11+Math.floor(rand()*24),h=Math.floor(11+rand()*(18+Math.max(0,1-Math.abs(x-335)/78)*94+Math.max(0,1-Math.abs(x-530)/65)*65)),y=155-h;
s+=`<g fill="${layer?'#113948':'#45747b'}"><path d="M${x} 155v-${h}h${w}v${h}"/><path d="M${x+3} ${y}v-5h${w/2}v5"/><path d="M${x} ${y}h${w}v${h}" fill="none" stroke="#89b3aa" stroke-width=".8"/></g>`;
if(layer)for(let t=y+4;t<150;t+=6){for(let k=x+3;k<x+w-2;k+=5)if(rand()>.43)s+=`<path d="M${k} ${t}h2" stroke="${rand()>.65?'#f4c678':'#71a39e'}" opacity=".7" stroke-width="2"/>`}
x+=w+rand()*4}}
s+=`<path d="M0 153h670v52H0Z" fill="#103744"/><path d="M0 156h670" stroke="#64afa7"/>`;
for(let i=0;i<276;i++){let x=rand()*680,y=157+rand()*48;s+=`<path d="M${x} ${y}h${3+rand()*34}" stroke="${Math.abs(x-415)<42?'#fbcc89':'#6baba9'}" opacity="${.11+rand()*.54}"/>`}
s+=`<path fill="#ffe0a2" d="M387 160h40l-7 5h-27Zm18-4v-41l-16 41Zm3 0v-32l13 32Z"/><path d="M371 62q6-2 10 3 3-6 10-6M397 43q4-1 8 2 2-5 8-5" stroke="#f2d29f" stroke-width="1.7" fill="none"/>`;
for(const [x,y,k,a] of [[567,51,1,-11],[613,87,.74,7],[539,101,.63,-18],[242,126,.34,-11]]){
s+=`<g transform="translate(${x} ${y}) scale(${k}) rotate(${a})" fill="#072733"><path d="M-2 0Q15 90 -8 170H3Q20 76 2 0Z"/>`;
for(let i=0;i<9;i++){let t=i*35-51;s+=`<g transform="rotate(${t})"><path d="M0 0Q28-26 65 5Q34-9 0 3"/>`;
for(let m=4;m<57;m+=3){let n=-.008*m*(61-m);s+=`<path d="M${m} ${n-2}l${rand()*6+4} ${rand()*8+6} -3 -8Z"/>`}s+='</g>'}s+='</g>'}
return s+'</svg>'}
const scene=coast();
const areas=['Personal injury','Family law','Corporate'];
const cities=['Boca Raton','Fort Lauderdale','West Palm Beach','Miami','Delray Beach'];
const sizes=['Boutique (1–20)','Midsize (21–100)','Large (101+)'];
const firms=['Pelican Key Law','Inlet & Shore LLP','Seaglass Legal Group','Palm Quay Law','Mariner & Vale LLP','Harbor Gate Legal','Blue Heron Counsel','Cypress Row LLP','Coastal Summit Law'];
const skills=[['Jury trials','Pre-suit settlements','Auto accidents','Medical malpractice','Premises liability'],['Mediation','Complex divorce','Child custody','Prenuptial agreements','Collaborative divorce'],['Mergers & acquisitions','Private equity','Commercial contracts','Corporate governance','Startup financing']];
const names='Elena Brooks|David Mercer|Sofia Bennett|Marcus Calder|Natalie Ellis|Adrian Cole|Caroline Dunn|Jordan Hayes|Amelia Ross|Daniel Vega|Nina Blake|Miles Kim|Eva Clark|Simon West|Diana Mills|Alicia Monroe|Henry Shaw|Lena Ortiz|Grant Wallace|Nadia Hall|Aaron Hayes|Laura Price|Jamie Fields|Ben Graham|Olivia Cross|Peter Mason|Ava Woods|Noel Scott|Abigail Kent|Martin Lowell|Carmen Stone|Evan Dean|Anita Jordan|Rafael Adams|Claire King|Alan Ortiz|Priya Nelson|Oliver Crane|Grace Banks|Eli Walker|Sonia Bell|Timothy Moss|Heather Long|Leon Wright|Irene Page'.split('|');
const people=names.map((name,id)=>{
let a=Math.floor(id/15),j=id%15,f=(j*4+a)%9;
let tags=[skills[a][j%5],skills[a][(j+1+Math.floor(j/5))%5]];
if(j%2===0)tags.push('Spanish fluency');
return {id,name,area:areas[a],city:cities[(j+Math.floor(j/5)*2+a)%5],size:sizes[f%3],firm:firms[f],years:[9,12,6,8,13,5,7,14,11,10,3,17,2,21,24][j],tags,email:name.toLowerCase().replace(' ','.')+'@example.com',source:j%2?'Bar directory':'Firm profile',verified:j%4!==1}
});
const initial=()=>({page:0,form:{area:areas[0],city:'South Florida',size:'Any firm size',years:'5–15 years',skill:'No preference'},search:null,selected:[],drafts:{},active:null,events:[],searches:0,count:0,approvals:0,sent:0,replies:0,monthly:6,mins:15});
let s=data?.state||initial();
const save=()=>setStateValue('snapshot',JSON.parse(JSON.stringify(s)));
const btn=(act,title,cl='btn',disabled=false)=>`<button type="button" data-act="${act}" class="${cl}" ${disabled?'disabled':''}>${title}</button>`;
const status=p=>`<span class="badge ${p.verified?'green':''}">${p.verified?icon('check',16)+' Sample verified':'Needs check'}</span><small>Verify before outreach</small>`;
const ava=p=>`<span class="avatar">${p.name.split(' ').map(n=>n[0]).join('')}</span>`;
const safety=`<div class="safe">${icon('shield',31)}<div><strong>You have the final say.</strong>Only approved drafts can enter the simulation. No real email can be sent.</div></div>`;
const when=()=>new Date().toLocaleString('en-US',{month:'short',day:'numeric',hour:'numeric',minute:'2-digit',second:'2-digit',timeZone:'America/New_York',timeZoneName:'short'});
function log(text){s.events.unshift({at:when(),text})}
function matches(q){
let [low,high]={'Any experience':[0,99],'1–5 years':[1,5],'5–15 years':[5,15],'10+ years':[10,99],'15+ years':[15,99]}[q.years];
return people.filter(p=>p.area===q.area&&(q.city==='South Florida'||p.city===q.city)&&(q.size==='Any firm size'||p.size===q.size)&&p.years>=low&&p.years<=high&&(q.skill==='No preference'||p.tags.includes(q.skill)))
}
function field(k,label,choices,full=false){return `<label class="${full?'full':''}"><span>${label}</span><select id="${k}">${choices.map(v=>`<option ${v===s.form[k]?'selected':''}>${e(v)}</option>`).join('')}</select></label>`}
const summary=q=>[q.area,q.city,q.years,q.size,q.skill==='No preference'?'':q.skill].filter(Boolean).map(e).join(' · ');
function search(){
let found=matches(s.form);
return `<div class="grid"><section class="paper"><div class="eyebrow">New search</div><h2>Who are you looking for?</h2><div class="fields">
${field('area','Practice area',areas)}
${field('city','City or metro',['South Florida',...cities])}
${field('size','Firm size',['Any firm size',...sizes])}
${field('years','Years admitted',['Any experience','1–5 years','5–15 years','10+ years','15+ years'])}
${field('skill','Must-have experience',['No preference',...skills[areas.indexOf(s.form.area)],'Spanish fluency'],true)}
</div><div class="actions">${btn('defaults',icon('undo',18)+' Reset filters','small')}${btn('build','Build my list '+icon('right'),'main',!found.length)}</div>
${!found.length?'<p class="note">No sample matches. Try a wider area or reset filters.</p>':''}</section>
<aside class="stack"><section class="paper preview" aria-live="polite"><div class="eyebrow">${icon('people',22)} Search preview</div>
<div class="flex"><span class="num">${found.length}</span><div><strong>${found.length===1?'attorney':'attorneys'} matched</strong><br><small>From 45 fictional profiles</small></div></div>
${found.slice(0,3).map(p=>`<div class="person">${ava(p)}<div><strong>${p.name}</strong><small>${p.city} · ${p.years} years</small></div></div>`).join('')}
${found.length>3?`<div class="small" style="padding-top:12px">+ ${found.length-3} more in your list</div>`:''}</section>${safety}</aside></div>
${found.length?lesson(found[0]):''}`}
function lesson(p){
const prompt=`I’m Paul, a legal recruiter. Write a confidential introduction to ${p.name.split(' ')[0]} about a South Florida ${p.area==='Corporate'?'corporate law':p.area.toLowerCase()} opening.\n\nUse only these fictional facts: ${p.name} works at ${p.firm} in ${p.city}. The sample profile lists ${p.tags.join(', ')}.\n\nGive me a short subject and a friendly email under 65 words. Ask for a ten-minute call. Don’t assume interest or invent pay, achievements or client details. Flag anything I need to verify separately. Draft only. Do not send.`;
return `<details class="paper lesson"><summary>Try this search in ChatGPT</summary><p>Use this exercise to practice giving AI a task, the facts and a limit. The example changes with your search.</p>
<textarea readonly aria-label="Practice prompt" rows="7">${e(prompt)}</textarea>
${btn('copy','Copy practice prompt','minor')}<p>Then ask, “Can you make that sound more like a phone call and cut it to 40 words?” Check every claim against the sample profile.</p></details>`}

function list(){
let found=matches(s.search),n=s.selected.length;
return `<section class="paper"><div class="between listtop"><div><div class="eyebrow">Candidate list</div><h2>${found.length} ${found.length===1?'attorney':'attorneys'} matched</h2><p>${summary(s.search)}</p></div>${btn('csv',icon('download')+' Save list','minor')}</div>
<div class="safe">${icon('clock',26)}<div>Manual lookup estimate <b>4 hours</b> · Illustrative lookup target <b>3 minutes</b>. All names, sources and checks are simulated.</div></div>
<div class="bar"><div class="flex">${btn('all',n===found.length?'Clear selection':'Select all','minor')}<strong aria-live="polite">${n} selected</strong></div>${btn('write',`Review drafts ${icon('right')}`,'main',!n)}</div>
${found.map(p=>`<label class="row"><input aria-label="Select ${p.name}" type="checkbox" value="${p.id}" ${s.selected.includes(p.id)?'checked':''}><div class="flex">${ava(p)}<div><strong>${p.name}</strong><small>${p.firm}</small><small>${p.size}</small></div></div><div>${p.city}<small>${p.years} years admitted</small><small>${p.area}</small></div><div><div style="font-size:16px">${p.email}</div><small>${p.source} · Sample</small><small>${p.tags.join(' · ')}</small></div><div>${status(p)}</div></label>`).join('')}
<div class="actions">${btn('0',icon('left')+' Change search','')}${btn('write',`Review drafts (${n}) ${icon('right')}`,'main',!n)}</div></section>`}

function makeDraft(id,style='Warm'){
const p=people[id],first=p.name.split(' ')[0],area=p.area==='Corporate'?'corporate law':p.area.toLowerCase();
const focus=(s.search.skill==='No preference'?p.tags[0]:s.search.skill).replace('Spanish fluency','Spanish-language client work').replace(/^./,c=>c==='S'&&s.search.skill==='Spanish fluency'?c:c.toLowerCase());
const messages={
Warm:`Hi ${first},\n\nYour work in ${focus} at ${p.firm} caught my eye. I’m helping a South Florida firm find a ${area} attorney, and I thought of you.\n\nWould you be open to a quick, confidential call this week? I’d like to hear what would make a move worthwhile for you.\n\nBest,\nPaul`,
Direct:`Hi ${first},\n\nI’m handling a confidential ${area} search in South Florida. Your experience with ${focus} stood out.\n\nDo you have ten minutes this week? I can give you the details and you can tell me if it’s worth pursuing.\n\nPaul`,
Brief:`Hi ${first},\n\nYour work in ${focus} caught my attention. Could we talk for ten minutes about a confidential ${area} opening in South Florida?\n\nPaul`};
return {style,subject:style==='Brief'?`A quick question, ${first}`:`Confidential ${area} search in South Florida`,body:messages[style],status:'Draft',edited:false}
}
function ready(){return s.selected.filter(id=>s.drafts[id]?.status==='Approved'&&s.drafts[id].subject.trim()&&s.drafts[id].body.trim())}
function drafts(){
const id=s.active,p=people[id],d=s.drafts[id],open=d.status==='Draft',sent=d.status==='Simulated';
return `<div class="grid drafts"><section class="paper"><div class="between"><div class="eyebrow">Draft ${s.selected.indexOf(id)+1} of ${s.selected.length}</div><div class="badge green">${d.status}</div></div>
<h2>${p.name}</h2><p style="overflow-wrap:anywhere">${p.email} · Sample</p>
<div style="margin-top:8px">${status(p)}</div>
<details><summary>Why this attorney?</summary><p>${p.area} · ${p.city} · ${p.years} years admitted · ${p.size}</p><p>${p.firm} lists ${p.tags.join(', ')}. Source is a fictional ${p.source.toLowerCase()}.</p></details>
${open?`<div class="stack"><div class="flex" style="flex-wrap:wrap"><strong>Tone</strong>${['Warm','Direct','Brief'].map(x=>btn('tone-'+x,x,d.style===x?'minor main':'minor')).join('')}</div>
<label><span>Subject</span><input maxlength="160" id="subject" value="${e(d.subject)}"></label>
<label><span>Message <small> · Edit in place</small></span><textarea maxlength="3200" rows="9" id="body">${e(d.body)}</textarea></label>
<small>Personalized from a sample template. Use fictional details only.</small></div>
<div class="actions">${btn('skip','Skip this draft','btn')}${btn('approve',icon('check')+' Approve draft','main',!d.subject.trim()||!d.body.trim())}</div>`:
`<b>${e(d.subject)}</b><div class="message">${e(d.body)}</div><div class="actions">${!sent?btn('edit',d.status==='Approved'?'Edit & remove approval':'Restore draft'):''}${btn('3','View approval queue '+icon('right'),'main')}</div>`}
</section>
<aside class="stack"><section class="paper"><h3>Outreach drafts</h3><div class="choices">${s.selected.map(i=>`<button data-act="pick-${i}" class="pick ${i===id?'active':''}">${ava(people[i])}<div>${people[i].name}<small>${s.drafts[i].status}</small></div></button>`).join('')}</div>
<div class="actions">${btn('3',`Approval queue (${ready().length}) ${icon('right')}`,'btn')}</div></section>${safety}</aside></div>`}
function projection(){let m=s.monthly*(240-s.mins); return `<div class="num" style="font-size:44px">${Number((m/60).toFixed(1))} hrs</div><strong>Estimated time back per month</strong><p class="small" style="margin-top:10px">${s.monthly} searches × ${240-s.mins} minutes saved each. Assumes four hours of manual work per search. This is a projection.</p>`}
function queue(){
let ids=ready(),held=s.selected.filter(id=>['Draft','Skipped'].includes(s.drafts[id]?.status));
return `<div class="grid"><div class="stack"><section class="paper"><div class="eyebrow">Approval queue</div>
<h2>${ids.length?`${ids.length} approved ${ids.length===1?'email':'emails'}`:s.sent?'Simulation complete':'No approved drafts yet'}</h2>
<p>${held.length?`${held.length} held back · ${held.map(i=>people[i].name).join(', ')}.`:ids.length?'Review the exact wording before you simulate sending.':s.sent?'No real emails were sent.':'Only drafts you approve will appear here.'}</p>
${ids.map(id=>{let d=s.drafts[id],p=people[id];return `<div class="rule"></div><div class="between"><strong>${p.name}</strong>${btn('pick-'+id,'Review','minor')}</div><p class="small" style="overflow-wrap:anywhere">${p.email}</p>${status(p)}<details open><summary>${e(d.subject)}</summary><div class="message">${e(d.body)}</div></details>`}).join('')}
${s.sent?`<div class="safe" style="margin-top:16px">${icon('check')} ${s.sent} simulated in this session. Real emails sent · 0</div>`:''}
<div class="actions">${s.selected.length?btn('write','Review drafts','btn'):btn('0','Start a search')}${btn('send',`${icon('lock')} Simulate send (${ids.length})`,'main',!ids.length)}</div></section>
<section class="paper"><div class="between"><h3>Activity log</h3>${btn('report',icon('download')+' Report','minor',!s.events.length)}</div>
${s.events.map(ev=>`<div class="log"><small>${e(ev.at)}</small><br>${e(ev.text)}</div>`).join('')||'<p>Actions from this session will appear here.</p>'}</section></div>
<aside class="stack">${safety}<section class="paper"><h3>Session report</h3><div class="stats">${[['Searches',s.searches],['Matches',s.count],['Approvals',s.approvals],['Replies',s.replies]].map(([k,v])=>`<div class="stat"><small>${k}</small>${k==='Replies'?`<input id="replies" aria-label="Manual reply count" type="number" value="${v}" min="0" max="${s.sent}" ${!s.sent?'disabled':''}>`:`<div class="num">${v}</div>`}</div>`).join('')}</div>
<small>Counts include repeat searches and approvals. Enter replies manually after a simulation.</small></section>
<section class="paper preview"><div class="eyebrow">Your time</div><div id="estimate" aria-live="polite">${projection()}</div><div class="rule"></div>
<label><span>Searches a month · <b id="monthVal">${s.monthly}</b></span><input type="range" id="monthly" min="1" max="40" value="${s.monthly}"></label>
<label><span>Minutes per search with review · <b id="minVal">${s.mins}</b></span><input id="mins" type="range" min="5" step="5" max="240" value="${s.mins}"></label></section></aside></div>`}
function csv(rows,file){
const content=rows.map(row=>row.map(x=>'"'+String(x).replace(/"/g,'""')+'"').join(',')).join('\r\n');
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\uFEFF',content],{type:'text/csv;charset=utf-8'}));a.download='ClearTide-Sample-'+file+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2500)
}
function confirmBox(title,body,action,confirm){
let box=$('dialog');box.innerHTML=`<h3>${title}</h3><p style="margin-top:12px">${body}</p><div class="actions">${btn('cancel','Cancel')}${btn(action,confirm,'main')}</div>`;box.showModal()
}
function draw(top=false){
root.innerHTML=`<div class="banner"><div class="wrap"><div class="top between"><div class="logo">${logo}ClearTide<span>Legal Recruiting</span></div><div class="stamp">Sample data · Demo</div></div><div class="hero">${scene}<h1>Paul’s Recruiting Assistant</h1><p>Aim to cut four hours of research to minutes. <br><b>Nothing sends without your okay.</b></p></div></div></div>
<nav class="steps" aria-label="Recruiting steps"><div class="wrap">${['<span><span class="long">New </span>Search</span>','Candidates','Drafts','<span>Approval<span class="long"> & report</span></span>'].map((x,i)=>btn(i,`<span class="step">${i<s.page&&s.search&&(i!==2||s.selected.length)?icon('check',19):i+1}</span>${x}`,s.page===i?'on':i<s.page&&s.search&&(i!==2||s.selected.length)?'done':'',i===1&&!s.search||i===2&&!s.selected.length)).join('')}</div></nav>
<main class="wrap">${[search,list,drafts,queue][s.page]()}</main>
<footer class="wrap between"><div>ClearTide demo · Fictional records only · No live email</div>${btn('reset',icon('undo',16)+' Start over','')}</footer><dialog></dialog>`;
$('.on').setAttribute('aria-current','step');
if(top)root.scrollIntoView({block:'start',behavior:'instant'});
if(s.page===2&&$('.pick.active'))$('.choices').scrollLeft=$('.pick.active').offsetLeft-$('.choices').offsetLeft;
}
function go(i){s.page=i;draw(true);save()}
function select(ids){
const removed=s.selected.filter(x=>!ids.includes(x)&&s.drafts[x]?.status==='Approved');
for(let id of removed){s.drafts[id].status='Draft';log(`Approval removed · ${people[id].name}`)}
s.selected=ids;
ids.forEach(i=>{s.drafts[i]??=makeDraft(i)});
if(!ids.includes(s.active))s.active=ids[0]??null;
draw();save()
}
root.onchange=ev=>{
let el=ev.target;
if(el.tagName==='SELECT'){s.form[el.id]=el.value;if(el.id==='area')s.form.skill='No preference';draw();$('#'+el.id).focus({preventScroll:true});save()}
if(el.type==='checkbox'){
const n=Number(el.value);
select(el.checked?[...s.selected,n]:s.selected.filter(i=>i!==n));$(`input[value="${n}"]`).focus({preventScroll:true})}
if(el.id==='replies'){s.replies=Math.min(s.sent,Math.max(0,Math.floor(Number(el.value)||0)));el.value=s.replies;save()}
if(['subject','body','mins','monthly'].includes(el.id))save()
};
root.oninput=ev=>{
let el=ev.target;
if(['body','subject'].includes(el.id)){
let d=s.drafts[s.active];if(d.status!=='Draft')return;
d[el.id]=el.value;d.edited=true;$('[data-act="approve"]').disabled=!d.subject.trim()||!d.body.trim()
}
if(el.type==='range'){s[el.id]=Number(el.value);$('#monthVal').textContent=s.monthly;$('#minVal').textContent=s.mins;$('#estimate').innerHTML=projection()}
};
root.onclick=ev=>{
let b=ev.target.closest('button');if(!b||b.disabled)return;
let a=b.dataset.act,id=s.active,d=s.drafts[id];
if(/^[0-3]$/.test(a))return go(Number(a));
if(a==='copy'){
let input=$('.lesson textarea');input.focus();input.select();
navigator.clipboard?.writeText(input.value).then(()=>b.textContent='Prompt copied').catch(()=>b.textContent='Select Copy to finish');
return}
if(a==='cancel')return $('dialog').close();
if(a==='reset')return confirmBox('Start over?','This clears all searches, drafts and activity in this session.','clear','Start over');
if(a==='clear'){s=initial();return go(0)}
if(a==='defaults'){s.form=initial().form;draw();return save()}
if(a==='build'&&s.selected.some(i=>s.drafts[i].status!=='Simulated'))return confirmBox('Replace this list?','The new search will clear the current drafts and approvals. Your session report stays available.','replace','Build new list');
if(['build','replace'].includes(a)){
let found=matches(s.form);if(!found.length)return;
s.search={...s.form};s.drafts={};s.selected=[];s.active=null;s.searches++;s.count+=found.length;
log(`Search ${s.searches} · ${summary(s.search).replace(/&amp;/g,'&')} · ${found.length} matches`);return go(1)}
if(a==='all'){let ids=matches(s.search).map(p=>p.id);return select(ids.length===s.selected.length?[]:ids)}
if(a==='csv')return csv([['Sample attorney','Fictional firm','Size','Practice','City','Years admitted','Sample email','Sample source','Experience','Sample check','Required action'],...matches(s.search).map(p=>[p.name,p.firm,p.size,p.area,p.city,p.years,p.email,p.source,p.tags.join(', '),p.verified?'Sample verified':'Needs check','Verify before outreach'])],'Candidates');
if(a==='report')return csv([['ClearTide demo','Sample data'],['Searches',s.searches],['Matches',s.count],['Approval actions',s.approvals],['Simulations',s.sent],['Real sends',0],['Manual replies',s.replies],['Searches per month',s.monthly],['Assumed minutes including review',s.mins],['Projected hours back per month',(s.monthly*(240-s.mins)/60).toFixed(1)],['Eastern time','Activity'],...s.events.map(v=>[v.at,v.text])],'Report');
if(a==='write'&&s.selected.length)return go(2);
if(a.startsWith('pick-')){s.active=Number(a.slice(5));return go(2)}
if(a.startsWith('tone-')&&d.edited)return confirmBox('Replace your edits?', 'Changing the tone creates a fresh subject and message.',a.replace('tone-','rewrite-'),'Change tone');
if(/^(tone|rewrite)-/.test(a)&&d.status==='Draft'){s.drafts[id]=makeDraft(id,a.split('-')[1]);draw();return save()}
if(a==='edit'&&['Approved','Skipped'].includes(d.status)){d.status='Draft';log(`Reopened for review · ${people[id].name}`);return go(2)}
if(['approve','skip'].includes(a)&&d.status==='Draft'){
if(a==='approve'&&(!d.subject.trim()||!d.body.trim()))return;
d.status=a==='approve'?'Approved':'Skipped';
if(a==='approve')s.approvals++;
log(`${d.status} · ${people[id].name}`);
let next=s.selected.find(i=>s.drafts[i].status==='Draft');
if(next===undefined)return go(3);s.active=next;return go(2)}
if(a==='send'&&ready().length)return confirmBox('Simulate sending?',`Approved only · ${ready().map(i=>people[i].name).join(', ')}. This writes to the demo log. No email leaves ClearTide.`,'simulate','Confirm simulation');
if(a==='simulate'&&$('dialog').open&&s.page===3){
for(let i of ready()){s.drafts[i].status='Simulated';s.sent++;log(`Simulated send · ${people[i].name} · No delivery`)}
return go(3)}
};
draw();
}
'''

assistant = st.components.v2.component(
    "cleartide_recruiting", html='<div id="ct"></div>', css=CSS, js=JS
)


def remember():
    st.session_state.recruiting = st.session_state.desk.snapshot


assistant(
    key="desk",
    data={"state": st.session_state.get("recruiting")},
    on_snapshot_change=remember,
)
