# python3 free.py <public dir>   Free public pages (search) that lead to a course. Source: src_free/*.json (public)
import json,sys,os,re,html
out=sys.argv[1]; B='https://amitai-levi-academy.web.app'
head=re.search(r'const head=`(.*?)`;',open('build.mjs',encoding='utf-8').read(),re.S).group(1)
names=['prompts-business','chatgpt-beginners','prompts-teachers']
P={n:json.load(open(f'src_free/{n}.json',encoding='utf-8')) for n in names if os.path.exists(f'src_free/{n}.json')}
e=html.escape
for n,p in P.items():
    items=''.join(f'<section class="k" id="p{i+1}"><h2>{i+1}. {e(x["t"])}</h2><div class="prompt"><p>{e(x["p"])}</p><button class="btn btn-s sm" type="button">העתקה</button></div><p class="why">{e(x["n"])}</p></section>' for i,x in enumerate(p['items']))
    more=''.join(f'<li><a href="/free/{m}/" style="text-decoration:underline">{e(q["h1"])}</a></li>' for m,q in P.items() if m!=n)
    buy=f'<section class="buy"><h2>{e(p["cta"])}</h2><p>{e(p["ctaText"])}</p><a class="btn btn-p" href="/kurs/{p["course"]}/">לשיעור ראשון, בחינם</a><small>הקורס המלא: {p["price"]} ₪, תשלום חד־פעמי.</small></section>'
    os.makedirs(f'{out}/free/{n}',exist_ok=True)
    open(f'{out}/free/{n}/index.html','w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])} | ללמוד וללמד</title><meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{B}/free/{n}/"><meta property="og:title" content="{e(p["h1"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:image" content="{B}/og.png"><meta property="og:type" content="article">
{head}<link rel="stylesheet" href="/kurs/kurs.css"><style>main section.k,main section.k+section.k{{margin:14px 0 0!important;font-size:18px}}main .k h2{{font-size:24px}}.prompt p{{white-space:pre-line}}.fill{{font-weight:700}}</style></head><body>
<header><div class="wrap nav"><a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a><a class="btn btn-s sm" href="/kurs/">לכל הקורסים</a></div></header>
<main class="wrap"><section><span class="tag">בחינם, בלי הרשמה</span><h1>{e(p["h1"])}</h1><p class="lead">{e(p["lead"])}</p></section>
<section class="buy"><h2>איך משתמשים?</h2><ol class="do">{"".join(f"<li>{e(s)}</li>" for s in p["how"])}</ol></section>
{items}
{buy}
<section><h2>עוד בחינם</h2><ul>{more}<li><a href="/kita/" style="text-decoration:underline">שיעור ראשון בקורס יסודות AI</a></li></ul></section></main>
<footer><div class="wrap">© 2027 אמיתי לוי יזמות בע״מ · <a href="/kurs/#terms">תנאים</a></div></footer>
<script>document.querySelectorAll('.prompt button').forEach(b=>b.onclick=()=>{{const p=b.previousElementSibling;navigator.clipboard.writeText(p.textContent).then(()=>b.textContent='הועתק ✓',()=>getSelection().selectAllChildren(p))}})</script></body></html>''')
s=open(out+'/sitemap.xml',encoding='utf-8').read()
for n in P:
    u=f'<url><loc>{B}/free/{n}/</loc></url>'
    if u not in s: s=s.replace('</urlset>',u+'\n</urlset>')
open(out+'/sitemap.xml','w',encoding='utf-8').write(s); print(list(P))
