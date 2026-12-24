// node build.mjs <public dir>  Reads src/*.json (private) and secrets.json (private), writes locked pages.
import fs from 'node:fs';import crypto from 'node:crypto';
const out=process.argv[2],C=JSON.parse(fs.readFileSync('courses.json')),tpl=fs.readFileSync('page.html','utf8');
const S=fs.existsSync('secrets.json')?JSON.parse(fs.readFileSync('secrets.json')):{};
const pay=fs.existsSync('pay.json')?JSON.parse(fs.readFileSync('pay.json')):{};
const head=`<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='32' fill='%230d4a3a'/%3E%3Ctext x='32' y='45' font-size='38' font-family='Arial' font-weight='700' text-anchor='middle' fill='%23ffd45e'%3Eל%3C/text%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/lessons/lesson.css?v=6">`;
const js=x=>JSON.stringify(x).replace(/</g,'\\u003c');
fs.mkdirSync(out+'/kurs',{recursive:true});fs.copyFileSync('kurs.css',out+'/kurs/kurs.css');
for(const c of C){const L=JSON.parse(fs.readFileSync(`src/${c.id}.json`));
 if(L.length!==6)throw c.id;for(const l of L)if(l.check.some(q=>!q.options[q.answer]||q.options.length!==3)||l.prompts.length!==3||!l.example.good)throw c.id+' '+l.title;
 S[c.id]??=crypto.randomBytes(18).toString('hex');
 const iv=crypto.randomBytes(12),k=crypto.createHash('sha256').update(S[c.id]).digest(),e=crypto.createCipheriv('aes-256-gcm',k,iv),body=Buffer.concat([iv,e.update(JSON.stringify(L.slice(1)),'utf8'),e.final()]);
 const lock=Buffer.concat([body,e.getAuthTag()]).toString('base64');
 let T=tpl;if(!pay[c.id])T=T.replace(/<a class="btn sun" id="buy1"[^>]*>[^<]*<\/a>/,'').replace(/<a class="btn btn-p" id="buy2"[^>]*>[^<]*<\/a>/,'<b id="buy2">התשלום ייפתח בקרוב</b>').replace(/const a=el\('a','btn btn-p','לקורס המלא[^;]*;a\.href=[^;]*;v\.append\(a\);/,"v.append(el('b','','התשלום ייפתח בקרוב'));").replace("if(cur+1<TITLES.length){","if(cur+1<TITLES.length&&open){");
 const v={ID:c.id,TITLE:c.title,DESC:c.desc,LEAD:c.lead,FOR:c.for,PRICE:c.price,PAY:pay[c.id]||'#',HEAD:head,FREE:js(L[0]),TITLES:js(L.map(l=>l.title)),LOCK:lock};
 fs.mkdirSync(`${out}/kurs/${c.id}`,{recursive:true});fs.writeFileSync(`${out}/kurs/${c.id}/index.html`,T.replace(/__([A-Z]+)__/g,(m,x)=>v[x]??m))}
const enc=(id,x)=>{S[id]??=crypto.randomBytes(18).toString('hex');const iv=crypto.randomBytes(12),e=crypto.createCipheriv('aes-256-gcm',crypto.createHash('sha256').update(S[id]).digest(),iv);return Buffer.concat([iv,e.update(JSON.stringify(x),'utf8'),e.final(),e.getAuthTag()]).toString('base64')};
{const K=JSON.parse(fs.readFileSync('src/kita.json')),X=fs.existsSync('src/kita_extra.json')?JSON.parse(fs.readFileSync('src/kita_extra.json')):[],v={PAY:pay.kita||'/#join',BUYTXT:pay.kita?`לקורס המלא · ${pay.kitaPrice} ₪`:'לפרטים',HEAD:head,FREE:js(K[0]),TITLES:js(K.map(l=>l.title)),LOCK:''};K.forEach((l,i)=>Object.assign(l,X[i]||{}));v.FREE=js(K[0]);v.LOCK=enc('kita',K.slice(1));fs.mkdirSync(out+'/kita',{recursive:true});fs.writeFileSync(out+'/kita/index.html',fs.readFileSync('kita.html','utf8').replace(/__([A-Z]+)__/g,(m,x)=>v[x]??m))}
fs.mkdirSync(out+'/kurs/all',{recursive:true});
{const lock=enc('all',Object.fromEntries(C.map(c=>[c.id,S[c.id]])));fs.writeFileSync(out+'/kurs/all/index.html',`<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><title>שלושת הקורסים שלי | ללמוד וללמד</title>${head}<link rel="stylesheet" href="/kurs/kurs.css"></head><body>
<header><div class="wrap nav"><a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a></div></header>
<main class="wrap"><section><span class="tag">החבילה המלאה</span><h1>שלושת הקורסים</h1><p class="lead" id="m" role="status">פותחים…</p><button class="btn sun" id="c" type="button" hidden>העתקת הקישור האישי</button></section>
<section class="list" id="l" hidden>${C.map(c=>`<article class="k"><h2>${c.title}</h2><a class="btn btn-p" href="/kurs/${c.id}/">להתחיל</a></article>`).join('')}</section></main>
<script>(async()=>{const $=i=>document.getElementById(i),g=()=>{try{return JSON.parse(localStorage.getItem('lv.all.code'))}catch(e){return null}},q=(new URLSearchParams(location.search).get('k')||'').split(/[?&]/)[0].replace(/\\/+$/,''),code=q||g();
if(!code){$('m').innerHTML='כאן נפתחת החבילה אחרי התשלום. <a href="/kurs/#all">לפרטים</a>';return}
try{const d=Uint8Array.from(atob('${lock}'),c=>c.charCodeAt(0)),k=await crypto.subtle.importKey('raw',await crypto.subtle.digest('SHA-256',new TextEncoder().encode(code)),'AES-GCM',false,['decrypt']),o=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:d.slice(0,12)},k,d.slice(12))));
for(const i in o)localStorage.setItem('lv.'+i+'.code',JSON.stringify(o[i]));localStorage.setItem('lv.all.code',JSON.stringify(code));if(q)history.replaceState(null,'',location.pathname);
$('m').textContent='תודה! שלושת הקורסים פתוחים. שמרו את הקישור האישי, כדי לפתוח אותם גם במכשיר אחר.';$('l').hidden=$('c').hidden=false;const u=location.origin+'/kurs/all/?k='+code;$('c').onclick=()=>navigator.clipboard.writeText(u).then(()=>$('c').textContent='הועתק ✓',()=>$('c').textContent=u)}catch(e){$('m').textContent='הקישור לא נפתח. כתבו לנו בוואטסאפ 052-389-8467 ונעזור.'}})()</script></body></html>`)}
fs.writeFileSync('secrets.json',JSON.stringify(S));
fs.writeFileSync(out+'/kurs/index.html',`<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>קורסים דיגיטליים ב־AI | ללמוד וללמד</title><meta name="description" content="שלושה קורסים דיגיטליים קצרים ב־AI: למתחילים, לעסק קטן ולמורים. שיעור ראשון בחינם."><link rel="canonical" href="https://amitai-levi-academy.web.app/kurs/"><meta property="og:title" content="קורסים דיגיטליים ב־AI"><meta property="og:image" content="https://amitai-levi-academy.web.app/og.png">
${head}<link rel="stylesheet" href="/kurs/kurs.css"></head><body>
<header><div class="wrap nav"><a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a><a class="btn btn-s sm" href="/">לאקדמיה</a></div></header>
<main class="wrap"><section><span class="tag">המכללה הדיגיטלית</span><h1>לומדים AI. לבד, ובקצב שלכם.</h1><p class="lead">השיעור הראשון בכל קורס בחינם.</p></section>
${pay.kita?`<section class="buy"><h2>יסודות AI: הקורס הדיגיטלי המלא</h2><p>12 שיעורים, מבחן קצר בכל שיעור, דפי עבודה שנשמרים ותיק תוצרים. לומדים לבד.</p><b>${pay.kitaPrice} ₪</b><a class="btn btn-p" href="/kita/">לשיעור ראשון, בחינם</a></section>`:''}<section class="list">${C.map(c=>`<article class="k"><div><h2>${c.title}</h2><p>${c.short||c.lead}</p></div><div><b class="p">${c.price} ₪</b><p><a class="btn btn-p" href="/kurs/${c.id}/">לשיעור ראשון, בחינם</a></p></div></article>`).join('')}</section>
${pay.all?`<section class="buy" id="all"><h2>חבילה: שלושת הקורסים הקצרים</h2><b>179 ₪</b><span>18 שיעורים ו־54 בקשות מוכנות. בנפרד: 247 ₪. תשלום חד־פעמי, כולל מע״מ.</span><a class="btn btn-p" href="${pay.all}">לחבילה המלאה</a></section>`:''}
<section><h2>בחינם, בלי הרשמה</h2><ul><li><a href="/free/prompts-teachers/" style="text-decoration:underline">10 פרומפטים למורים</a></li><li><a href="/free/prompts-business/" style="text-decoration:underline">10 פרומפטים לעסקים קטנים</a></li><li><a href="/free/chatgpt-beginners/" style="text-decoration:underline">10 בקשות ראשונות למתחילים</a></li></ul></section>
<section id="terms"><h2>תנאים</h2><ul><li>המוכר: אמיתי לוי יזמות (Amitai Levi Ventures Ltd.), ח.פ 516498417, המלאכה 16, ראש העין.</li><li>מה מקבלים: גישה דיגיטלית לקורס, דרך קישור אישי. שום דבר לא נשלח בדואר.</li><li>המחיר בשקלים, כולל מע״מ. תשלום חד־פעמי, בלי מנוי.</li><li>הקורס לא נפתח או לא עובד? כתבו לנו בוואטסאפ <a href="https://wa.me/972523898467" dir="ltr">052-389-8467</a> ונתקן, או נחזיר את הכסף.</li><li>הקישור לשימוש אישי. נא לא להפיץ אותו.</li><li>ההתקדמות נשמרת רק בדפדפן שלכם. את פרטי התשלום ממלאים בדף של iCredit.</li><li>דף הסיום אישי, ואינו תעודה רשמית. שימוש בחלק מכלי ה־AI דורש חשבון אצל הספק שלהם.</li></ul></section></main>
<footer><div class="wrap">© 2027 אמיתי לוי יזמות בע״מ</div></footer></body></html>`);
console.log('ok');
