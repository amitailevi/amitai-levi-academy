#!/usr/bin/env python3
"""Builds public/lessons/<n>/index.html from scripts/lessons.json. Run: python3 scripts/build-lessons.py"""
import json, re, pathlib
from html import escape as e
root = pathlib.Path(__file__).resolve().parent.parent
L = json.loads((root/'scripts/lessons.json').read_text('utf-8'))
MONTH = {1:'חודש 1 · שולטים בכלים', 2:'חודש 2 · אוטומציה ותוכן', 3:'חודש 3 · יוצאים לשטח'}
home = (root/'public/index.html').read_text('utf-8')
icon = re.search(r'<link rel="icon"[^\n]*', home).group(0)
ul = lambda xs: '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
def goal(g):
    for o,n in (('לדעת מה','מה'),('להבין מה','מה'),('להכיר את כללי','את כללי')): g = g.replace(o,n,1) if g.startswith(o) else g
    return g
cards = {}
for i, x in enumerate(L, 1):
    F = x['flow']; assert sum(f[0] for f in F) == 90, i
    rows = ''
    for k, (mins, name, what) in enumerate(F):
        phase = 'פתיחה' if k == 0 else 'סיכום' if k == len(F)-1 else 'גוף השיעור'
        title = name if name not in (phase,) else ''
        body = f'<p>{e(what)}</p>'
        if k == 0: body = f'<p class="say"><b>המורה פותח ושואל:</b> ״{e(x["say"])}״</p><p><b>תשובות צפויות ומה עושים איתן:</b> {e(x["expect"])}</p><p><b>ממשיכים:</b> {e(what)}</p>'
        if k == x['ti']: body += '<div class="box"><b>הקניה: מה המורה מסביר</b>' + ul(x['teach']) + '</div>'
        if k == x['gi']: body += f'<div class="box game"><b>פעילות: {e(x["game"][0])}</b><p>{e(x["game"][1])}</p></div>'
        if k == len(F)-1: body += f'<p><b>סוגרים את השיעור:</b> {e(x["close"])}</p>'
        rows += f'<li><div class="stage"><span class="min"><b>{mins}</b> דק׳</span><span class="ph p{0 if k==0 else 2 if k==len(F)-1 else 1}">{phase}</span>{f"<h3>{e(title)}</h3>" if title else ""}</div>{body}</li>'
    prev = f'<a class="btn btn-s" href="/lessons/{i-1}/">→ שיעור {i-1}</a>' if i > 1 else '<span></span>'
    nxt = f'<a class="btn btn-s" href="/lessons/{i+1}/">שיעור {i+1} ←</a>' if i < 12 else '<span></span>'
    con = ''.join(f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in x['con'])
    qs = ''.join(f'<li><b>{e(q)}</b><span>כיוון: {e(d)}</span></li>' for q, d in x['q'])
    hard = ''.join(f'<li><b>{e(q)}</b><span>{e(d)}</span></li>' for q, d in x['hard'])
    sheet = ''.join(f'<div class="ln"><b>{e(q)}</b><i></i></div>' for q in x['sheet'])
    nextline = f'במפגש הבא: {L[i]["t"]}. להביא: {"; ".join(L[i]["prep"])}.' if i < 12 else 'תודה על הדרך. נמשיך ללמוד וללמד.'
    mail = f'שלום לכולם,\nתודה על מפגש {i}: {x["t"]}.\nהיום יצאנו עם: {x["out"]}.\nהמשימה לבית: {x["home"]}\n{nextline}\nנתקעתם? כתבו לי.\nאמיתי'
    page = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>מערך שיעור {i}: {e(x['t'])} | ללמוד וללמד</title>
<meta name="description" content="{e(x['about'])}">
{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/lessons/lesson.css?v=3">
</head>
<body>
<header><div class="wrap nav">
  <a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a>
  <a class="btn btn-s sm" href="/syllabus/#lesson-{i}">לסילבוס המלא</a>
</div></header>
<main class="wrap">
  <section>
    <span class="tag">{MONTH[x['m']]}</span>
    <h1><small>מערך שיעור {i} מתוך 12</small>{e(x['t'])}</h1>
    <p class="lead">{e(x['about'])}</p>
    <dl class="facts"><div><dt>תחום</dt><dd>{e(x['field'])}</dd></div><div><dt>משך</dt><dd>90 דקות</dd></div><div><dt>תוצר</dt><dd>{e(x['out'])}</dd></div></dl>
    <button class="btn btn-s sm" id="print" type="button">להדפסת המערך</button>
  </section>
  <section><h2>מטרות השיעור</h2><p class="pre">בסוף השיעור התלמיד ידע:</p>{ul(goal(g) for g in x['goals'])}</section>
  <section><h2>מושגים נלמדים</h2><dl class="con">{con}</dl></section>
  <section class="three">
    <div><h3>ציוד ומה מביאים</h3>{ul(x['prep'])}</div>
    <div><h3>כלים נלווים</h3>{ul(x['tools'])}</div>
    <div><h3>אמצעים פדגוגיים</h3>{ul(x['ped'])}</div>
  </section>
  <section><h2>מהלך השיעור</h2><ol class="flow">{rows}</ol></section>
  <section><h2>שאלות מנחות</h2><ul class="qa">{qs}</ul></section>
  <section><h2>בקשה לתרגול ב־AI</h2><blockquote id="prompt">{e(x['prompt'])}</blockquote><button class="btn btn-s sm copy" data-for="prompt" type="button">להעתיק את הבקשה</button></section>
  <section><h2>קשיים צפויים ואיך עוזרים</h2><ul class="qa">{hard}<li><b>טעות נפוצה</b><span>{e(x['miss'])}</span></li></ul></section>
  <section><h2>התאמה לסוג הכיתה</h2>{ul(['כיתה גדולה (10): תרגול בזוגות, ומציגים חלק מהתוצרים.','כיתה קטנה (3–5): כל אחד עובד על העסק שלו ומקבל תיקון אישי.','אחד על אחד: מדלגים על מה שכבר יודעים, והזמן הולך לתרגול.'])}</section>
  <section class="three two"><div><h3>הערכה: איך יודעים שהצלחנו</h3><p>{e(x['done'])}</p></div><div><h3>משימה לבית</h3><p>{e(x['home'])}</p></div></section>
  <section class="sheet"><h2>דף עבודה {i} לתלמיד</h2><p class="pre">שם: ____________________ תאריך: ____________</p>{sheet}</section>
  <section><h2>מייל לתלמידים אחרי השיעור</h2><blockquote id="mail">{e(mail)}</blockquote><button class="btn btn-s sm copy" data-for="mail" type="button">להעתיק את המייל</button></section>
  <div class="end">{prev}<a class="btn btn-p" href="/#join">להרשמה</a>{nxt}</div>
</main>
<footer>© 2027 אמיתי לוי יזמות בע״מ · ללמוד וללמד</footer>
<script>
document.getElementById('print').onclick=()=>print();
document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{{const t=document.getElementById(b.dataset.for);
  try{{await navigator.clipboard.writeText(t.textContent);b.textContent='הועתק ✓'}}catch{{getSelection().selectAllChildren(t);b.textContent='הטקסט מסומן, אפשר להעתיק'}}}});
</script>
</body>
</html>
'''
    d = root/f'public/lessons/{i}'; d.mkdir(parents=True, exist_ok=True)
    (d/'index.html').write_text(page, 'utf-8')
    cards[i] = (f'<details class="les" id="lesson-{i}"><summary><i>{i}</i><div><b>{e(x["t"])}</b><span>{e(x["s"])}</span><em>לחצו לתוכן ולמערך השיעור</em></div></summary>'
      f'<div class="in"><p>{e(x["about"])}</p><b>מה לומדים</b>{ul(x["goals"])}<p><b>יוצאים עם:</b> {e(x["out"])}</p>'
      f'<a class="btn btn-p" href="/lessons/{i}/">למערך השיעור המלא</a></div></details>')
# the syllabus on the home page is filled from the same data
home, n = re.subn(r'<(a|details) class="les".*?</\1>', lambda m, c=iter(range(1, 13)): cards[next(c)], home, flags=re.S)
assert n == 12, n
(root/'public/index.html').write_text(home, 'utf-8')
# the full syllabus on one page, each session linking to its plan
secs = ''
for m in (1, 2, 3):
    secs += f'<section><h2>{MONTH[m]}</h2><div class="syl">'
    for i, x in enumerate(L, 1):
        if x['m'] == m:
            secs += (f'<article id="lesson-{i}"><h3><i>{i}</i><a href="/lessons/{i}/">{e(x["t"])}</a></h3><p>{e(x["about"])}</p>{ul(x["goals"])}'
              f'<p class="gets"><b>יוצאים עם:</b> {e(x["out"])}</p><a class="btn btn-p sm" href="/lessons/{i}/" aria-label="למערך השיעור: {e(x["t"])}">למערך השיעור ←</a></article>')
    secs += '</div></section>'
head = page[:page.index('<title>')]
rest = page[page.index('<link rel="icon"'):page.index('<body>')]
(root/'public/syllabus').mkdir(exist_ok=True)
(root/'public/syllabus/index.html').write_text(head + '<title>הסילבוס המלא | ללמוד וללמד</title>\n<meta name="description" content="12 מפגשים, 3 חודשים. התוכן של כל מפגש וקישור למערך השיעור.">\n' + rest + f'''<body>
<header><div class="wrap nav">
  <a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a>
  <a class="btn btn-s sm" href="/#syllabus">לדף הבית</a>
</div></header>
<main class="wrap">
  <section><h1>הסילבוס המלא</h1><p class="lead">12 מפגשים, 3 חודשים. לוחצים על מפגש ונכנסים למערך השיעור.</p></section>
  {secs}
  <div class="end"><span></span><a class="btn btn-p" href="/#join">להרשמה</a><span></span></div>
</main>
<footer>© 2027 אמיתי לוי יזמות בע״מ · ללמוד וללמד</footer>
</body>
</html>
''', 'utf-8')
print('built', len(L))
