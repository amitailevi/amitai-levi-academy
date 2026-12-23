#!/usr/bin/env python3
"""Builds the 12 lesson plans, the syllabus page, the home-page cards and docs/course-syllabus.md from scripts/course.py.
Run: python3 scripts/build-lessons.py"""
import re, sys, pathlib
from html import escape as e
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root/'scripts')); sys.dont_write_bytecode = True
from course import COURSE as C, L, FRAME, FINAL, BREAK_AFTER, PROMPTS
N = len(L)
home = (root/'public/index.html').read_text('utf-8')
icon = re.search(r'<link rel="icon"[^\n]*', home).group(0)
ul = lambda xs, k='': f'<ul{f" class={k}" if k else ""}>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
ol = lambda xs: '<ol class="steps">' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ol>'
unit = lambda u: f'יחידה {u} · {C["units"][u][0]}'

def shell(title, desc, back, main, script=''):
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | ללמוד וללמד</title>
<meta name="description" content="{e(desc)}">
{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gveret+Levin&family=Rubik:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/lessons/lesson.css?v=6">
</head>
<body>
<header><div class="wrap nav">
  <a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a>
  <a class="btn btn-s sm" href="{back[0]}">{back[1]}</a>
</div></header>
<main class="wrap">
{main}
</main>
<footer>© 2027 אמיתי לוי יזמות בע״מ · ללמוד וללמד</footer>
<script>
document.querySelectorAll('.print').forEach(b=>b.onclick=()=>print());
document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{{const t=document.getElementById(b.dataset.for);
  try{{await navigator.clipboard.writeText(t.textContent);b.textContent='הועתק ✓'}}catch{{getSelection().selectAllChildren(t);b.textContent='הטקסט מסומן, אפשר להעתיק'}}}});
</script>
</body>
</html>
'''

def stage(x, i, key):
    if key == 'open':
        back = f'<p><b>חוזרים למשימה (3 דק׳):</b> {e(L[i-2]["home"])} שני תלמידים מספרים מה קרה.</p>' if i > 1 else '<p><b>היכרות (3 דק׳):</b> שם, מה אני עושה, ומה הייתי רוצה ש־AI יעשה במקומי.</p>'
        return '', back + f'<p class="say"><b>המורה שואל:</b> {e(x["say"])}</p><p><b>תשובות צפויות ומה עושים איתן:</b> {e(x["expect"])}</p>'
    if key in ('h1', 'h2'): return x[key][0], ul(x[key][1])
    if key == 'demo': return 'המורה מראה, הכיתה מנחה', ol(x['demo'])
    if key in ('p1', 'p2'):
        t, steps, ok = x[key]
        return t, ol(steps) + f'<p class="ok"><b>סימן להצלחה:</b> {e(ok)}</p>'
    return '', f'<p>{e(x["sum"])}</p><p><b>משימה לבית:</b> {e(x["home"])}</p>'

def appendix(x):
    title, items = x['ap']
    key = [t for t in items if t.startswith('למורה:')]; items = [t for t in items if t not in key]
    if '|' in items[0]:
        body = '<div class="scroll"><table><tr><th>תאריך</th><th>מוצר</th><th>כמות</th><th>סכום</th></tr>' + ''.join('<tr>' + ''.join(f'<td>{e(c.strip().removeprefix("כמות ").replace("(ריק)", ""))}</td>' for c in r.split('|')) + '</tr>' for r in items) + '</table></div>'
    else: body = ul(items, 'plain')
    if key: body += f'<details><summary>תשובות למורה</summary><p>{e(key[0][7:])}</p></details>'
    return f'<h2>נספח: {e(title)}</h2>{body}'

cards = {}
for i, x in enumerate(L, 1):
    rows, t0, clock = '', 0, []
    for key, mins, label in (FINAL if i == N else FRAME):
        title, body = stage(x, i, key)
        cls = {'open': 0, 'end': 2}.get(key, 1)
        rows += f'<li><div class="stage"><span class="min"><b>{mins}</b> דק׳</span><span class="ph p{cls}">{label}</span>{f"<h3>{e(title)}</h3>" if title else ""}<span class="at">דקה <bdi dir="ltr">{t0}–{t0+mins}</bdi></span></div>{body}</li>'
        t0 += mins
        if key == BREAK_AFTER: rows += '<li class="brk">הפסקה · 15 דקות</li>'; t0 += 15
    assert t0 == 150
    con = ''.join(f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in x['con'])
    qa = lambda xs, pre='': '<ul class="qa">' + ''.join(f'<li><b>{e(q)}</b><span>{pre}{e(d)}</span></li>' for q, d in xs) + '</ul>'
    rub = '<div class="scroll"><table class="rub"><tr><th>מה בודקים</th><th>לבד</th><th>בעזרה</th><th>עוד לא</th></tr>' + ''.join(f'<tr><td>{e(r)}</td><td></td><td></td><td></td></tr>' for r in x['rub']) + '</table></div>'
    sheet = ''.join(f'<div class="ln"><b>{e(q)}</b><i></i></div>' for q in x['sheet'])
    nextline = f'במפגש הבא: {L[i]["t"]}. להביא: {"; ".join(L[i]["prep"])}.' if i < N else 'תודה על הדרך. נמשיך ללמוד וללמד.'
    mail = f'שלום לכולם,\nתודה על מפגש {i}: {x["t"]}.\nיצאנו עם: {x["out"]}.\nהמשימה לבית: {x["home"]}\n{nextline}\nנתקעתם? כתבו לי.\nאמיתי'
    prev = f'<a class="btn btn-s" href="/lessons/{i-1}/">→ מפגש {i-1}</a>' if i > 1 else '<span></span>'
    nxt = f'<a class="btn btn-s" href="/lessons/{i+1}/">מפגש {i+1} ←</a>' if i < N else '<span></span>'
    main = f'''  <section>
    <span class="tag">{unit(x['unit'])}</span>
    <h1><small>מערך שיעור {i} מתוך {N}</small>{e(x['t'])}</h1>
    <p class="lead">{e(x['about'])}</p>
    <dl class="facts"><div><dt>משך</dt><dd>3 שעות אקדמיות והפסקה</dd></div><div><dt>רמה</dt><dd>מתחילים</dd></div><div><dt>תוצר</dt><dd>{e(x['out'])}</dd></div></dl>
    <button class="btn btn-s sm print" type="button">להדפסת המערך</button>
  </section>
  <section><h2>מטרות</h2><p class="pre">בסוף המפגש התלמיד ידע:</p>{ul(x['goals'])}</section>
  <section><h2>מה נלמד</h2>{ul(x['topics'])}</section>
  <section><h2>מושגים</h2><dl class="con c2">{con}</dl></section>
  <section class="three">
    <div><h3>מה מביאים</h3>{ul(x['prep'])}</div>
    <div><h3>כלים נלווים</h3>{ul(x['soft'] + ['נספח ודף עבודה, בסוף המערך'])}</div>
    <div><h3>אמצעים פדגוגיים</h3>{ul(x['ped'])}</div>
  </section>
  <section><h2>מהלך המפגש</h2><ol class="flow">{rows}</ol></section>
  <section><h2>שאלות מנחות</h2>{qa(x['q'], 'כיוון: ')}</section>
  <section><h2>בקשה מוכנה לתרגול</h2><blockquote id="prompt">{e(PROMPTS[i-1])}</blockquote><button class="btn btn-s sm copy" data-for="prompt" type="button">להעתיק את הבקשה</button></section>
  <section><h2>קשיים צפויים ואיך עוזרים</h2>{qa(x['hard'])}</section>
  <section><h2>התאמה לתלמידים</h2>{qa([['מתקדם מהר', x['adv']], ['קבוצה ארגונית, עד 10', 'תרגול בזוגות. חלק מהתוצרים מוצגים.'], ['קבוצת יסודות, 3–5', 'כל אחד עובד על המשימה שלו ומקבל תיקון אישי.'], ['אחד על אחד', 'מדלגים על מה שכבר ידוע. הזמן הולך לתרגול.']])}</section>
  <section><h2>הערכה</h2><p class="pre">המורה מסמן לכל תלמיד בסוף המפגש.</p>{rub}</section>
  <section class="apx">{appendix(x)}</section>
  <section class="sheet"><h2>דף עבודה {i} לתלמיד</h2><p class="pre">שם: ____________________ תאריך: ____________</p>{sheet}</section>
  <section><h2>מייל לתלמידים אחרי המפגש</h2><blockquote id="mail">{e(mail)}</blockquote><button class="btn btn-s sm copy" data-for="mail" type="button">להעתיק את המייל</button></section>
  <div class="end">{prev}<a class="btn btn-p" href="/syllabus/#lesson-{i}">לסילבוס</a>{nxt}</div>'''
    d = root/f'public/lessons/{i}'; d.mkdir(parents=True, exist_ok=True)
    (d/'index.html').write_text(shell(f'מערך שיעור {i}: {x["t"]}', x['about'], (f'/syllabus/#lesson-{i}', 'לסילבוס המלא'), main), 'utf-8')
    cards[i] = (f'<details class="les" id="lesson-{i}"><summary><i>{i}</i><div><b>{e(x["t"])}</b><span>{e(x["s"])}</span><em>לחצו לתוכן ולמערך השיעור</em></div></summary>'
      f'<div class="in"><p>{e(x["about"])}</p><b>מה לומדים</b>{ul(x["topics"])}<p><b>יוצאים עם:</b> {e(x["out"])}</p>'
      f'<a class="btn btn-p" href="/lessons/{i}/">למערך השיעור המלא</a></div></details>')

# home page: cards and unit titles
home, n = re.subn(r'<(a|details) class="les".*?</\1>', lambda m, c=iter(range(1, N+1)): cards[next(c)], home, flags=re.S); assert n == N, n
us = iter(C['units'].items())
def month(m):
    u, (name, sub, _) = next(us); return f'<div class="month">\n        <h3>{unit(u)}</h3><h4>{e(sub)}</h4>'
home, n = re.subn(r'<div class="month">\s*<h3>.*?</h3><h4>.*?</h4>', month, home, flags=re.S); assert n == 3, n
outs = iter(v[2] for v in C['units'].values())
home, n = re.subn(r'<div class="out">.*?</div>', lambda m: f'<div class="out"><b>התוצר:</b> {e(next(outs))}</div>', home); assert n == 3, n
(root/'public/index.html').write_text(home, 'utf-8')

# the full syllabus
jump = ''.join(f'<li><a href="#lesson-{i}"><i>{i}</i>{e(x["t"])}</a></li>' for i, x in enumerate(L, 1))
secs = ''
for u, (name, sub, out) in C['units'].items():
    secs += f'<section class="unit"><h2>{unit(u)}</h2><p class="pre">{e(sub)}</p>'
    for i, x in enumerate(L, 1):
        if x['unit'] == u:
            secs += (f'<article id="lesson-{i}"><h3><i>{i}</i><a href="/lessons/{i}/">{e(x["t"])}</a></h3><p>{e(x["about"])}</p>'
              f'<div class="cols"><div><b>נושאים</b>{ul(x["topics"])}</div><div><b>בסוף המפגש התלמיד ידע</b>{ul(x["goals"])}</div></div>'
              f'<dl class="line"><div><dt>מתרגלים</dt><dd>{e(x["p1"][0])} · {e(x["p2"][0])}</dd></div><div><dt>כלים</dt><dd>{e(", ".join(x["soft"]))}</dd></div><div><dt>תוצר</dt><dd>{e(x["out"])}</dd></div><div><dt>משימה לבית</dt><dd>{e(x["home"])}</dd></div></dl>'
              f'<a class="btn btn-p sm" href="/lessons/{i}/" aria-label="למערך השיעור: {e(x["t"])}">למערך השיעור המלא ←</a></article>')
    secs += '</section>'
row = lambda xs: '<div class="scroll"><table>' + ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in xs) + '</table></div>'
PROJ = 'כל תלמיד בוחר משימה אמיתית אחת ובונה לה פתרון: עוזר אישי, מחברת ידע, ערכת תוכן, ניתוח נתונים או אוטומציה קטנה. בוחרים רעיון במפגש 10, מתכננים במפגש 11 ומציגים ב־4 דקות במפגש 12.'
DONE = 'השתתפות ב־10 מפגשים לפחות, הגשת 9 משימות לפחות והצגת פרויקט גמר.'
main = f'''  <section><span class="tag">סילבוס</span><h1>{e(C['name'].split(':')[0])}<small class="after">{e(C['name'].split(':')[1].strip())}</small></h1><p class="lead">{e(C['why'])}</p>
    <dl class="facts">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in C['facts'])}</dl>
    <button class="btn btn-s sm print" type="button">להדפסה או שמירה כ־PDF</button></section>
  <section><h2>12 המפגשים במבט אחד</h2><ol class="jump">{jump}</ol></section>
  <section><h2>בסוף הקורס כל תלמיד:</h2>{ul(C['outcomes'])}</section>
  <section class="three two"><div><h3>למי זה מתאים</h3>{ul(C['who'])}</div><div><h3>איך לומדים</h3>{ul(C['method'])}</div></section>
  {secs}
  <section><h2>פרויקט הגמר</h2><p>{PROJ}</p></section>
  <section><h2>ציון ותנאי סיום</h2>{row(C['grade'])}<p class="pre" style="margin-top:12px"><b>כדי לסיים:</b> {DONE}</p></section>
  <section><h2>הכלים בקורס</h2>{row(C['tools'])}<p class="pre" style="margin-top:12px">מתחילים בגרסאות חינמיות. כלים משתנים, ולכן הרשימה מתעדכנת לפני כל מחזור.</p></section>
  <section class="three two"><div><h3>ומה אחר כך?</h3><p>קורס המשך למי שרוצה להטמיע AI בארגונים.</p></div><div><h3>מטמיעי AI לארגונים</h3><p><a class="btn btn-s sm" href="/syllabus/implementers/">לסילבוס קורס ההמשך</a></p></div></section>
  <div class="end"><span></span><a class="btn btn-p" href="/#join">להרשמה</a><span></span></div>'''
(root/'public/syllabus').mkdir(exist_ok=True)
(root/'public/syllabus/index.html').write_text(shell('הסילבוס המלא: יסודות הבינה המלאכותית', 'קורס בסיס למתחילים: 12 מפגשים, 36 שעות אקדמיות. נושאים, מטרות, תוצרים ומערך שיעור לכל מפגש.', ('/#syllabus', 'לדף הבית'), main), 'utf-8')

# the same syllabus as a text document
b = lambda xs: '\n'.join(f'- {t}' for t in xs)
md = f"<!-- נבנה אוטומטית מתוך scripts/course.py -->\n# {C['name']}\n\n{C['why']}\n\n" + b(f'**{a}:** {t}' for a, t in C['facts']) + f"\n\n## בסוף הקורס כל תלמיד:\n{b(C['outcomes'])}\n\n## למי\n{b(C['who'])}\n"
for i, x in enumerate(L, 1):
    if i == 1 or L[i-2]['unit'] != x['unit']: md += f"\n## {unit(x['unit'])}\n"
    md += f"\n### {i}. {x['t']}\n{x['about']}\n\n{b(x['topics'])}\n\n**תוצר:** {x['out']}  \n**לבית:** {x['home']}\n"
md += f"\n## פרויקט גמר\n{PROJ}\n\n## ציון\n" + b(f'{a}: {t}' for a, t in C['grade']) + f'\n\nתנאי סיום: {DONE}\n'
(root/'docs/course-syllabus.md').write_text(md, 'utf-8')

# follow-up course for implementers
from course_advanced import A
jump = ''.join(f'<li><a href="#s{i}"><i>{i}</i>{e(x["t"])}</a></li>' for i, x in enumerate(A['L'], 1))
secs = ''
for u, (name, sub) in A['units'].items():
    secs += f'<section class="unit"><h2>חלק {u} · {e(name)}</h2><p class="pre">{e(sub)}</p>'
    for i, x in enumerate(A['L'], 1):
        if x['u'] == u:
            secs += (f'<article id="s{i}"><h3><i>{i}</i>{e(x["t"])}</h3><p>{e(x["about"])}</p>'
              f'<div class="cols"><div><b>נושאים</b>{ul(x["topics"])}</div><div><b>בסוף המפגש המשתתף ידע</b>{ul(x["goals"])}</div></div>'
              f'<dl class="line"><div><dt>מתרגלים</dt><dd>{e(x["p"])}</dd></div><div><dt>תוצר</dt><dd>{e(x["out"])}</dd></div><div><dt>בשטח</dt><dd>{e(x["field"])}</dd></div></dl></article>')
    secs += '</section>'
main = f'''  <section><span class="tag">סילבוס · קורס המשך</span><h1>{e(A['name'])}<small class="after">{e(A['sub'])}</small></h1><p class="lead">{e(A['why'])}</p>
    <dl class="facts">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in A['facts'])}</dl>
    <button class="btn btn-s sm print" type="button">להדפסה או שמירה כ־PDF</button></section>
  <section><h2>10 נושאי הלימוד במבט אחד</h2><ol class="jump">{jump}</ol></section>
  <section><h2>בסוף הקורס כל משתתף:</h2>{ul(A['outcomes'])}</section>
  <section class="three two"><div><h3>למי זה מתאים</h3>{ul(A['who'])}</div><div><h3>איך לומדים</h3>{ul(A['method'])}</div></section>
  {secs}
  <section><h2>ציון ותנאי סיום</h2>{row(A['grade'])}<p class="pre" style="margin-top:12px"><b>כדי לסיים:</b> {e(A['done'])}</p></section>
  <section><h2>מתי יוצאים לארגון לבד</h2><p class="pre">סיום הקורס לא מספיק. צריך גם:</p>{ul(A['gate'])}</section>
  <div class="end"><a class="btn btn-s" href="/syllabus/">לקורס היסודות</a><a class="btn btn-p" href="/?track=advanced#join">לבקשת שיחת היכרות לשלב ב׳</a></div>'''
(root/'public/syllabus/implementers').mkdir(exist_ok=True)
(root/'public/syllabus/implementers/index.html').write_text(shell('סילבוס: מטמיעי AI לארגונים', 'הכשרה מקצועית לבוגרי קורס היסודות, בשני ערבים בשבוע ועם עבודת שטח בארגון.', ('/syllabus/', 'לקורס היסודות'), main), 'utf-8')
print('built', N, '+', len(A['L']))
