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
for i, x in enumerate(L, 1):
    assert sum(f[0] for f in x['flow']) == 90, (i, sum(f[0] for f in x['flow']))
    t = 0; rows = ''
    for mins, name, what in x['flow']:
        rows += f'<li><span class="min"><b>{mins}</b> דק׳</span><div><b>{e(name)}</b><p>{e(what)}</p></div></li>'
    prev = f'<a class="btn btn-s" href="/lessons/{i-1}/">→ שיעור {i-1}</a>' if i > 1 else '<span></span>'
    nxt = f'<a class="btn btn-s" href="/lessons/{i+1}/">שיעור {i+1} ←</a>' if i < 12 else '<span></span>'
    page = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>שיעור {i}: {e(x['t'])} | ללמוד וללמד</title>
<meta name="description" content="{e(x['about'])}">
{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/lessons/lesson.css">
</head>
<body>
<header><div class="wrap nav">
  <a class="logo" href="/"><i>ל</i><div>אמיתי לוי<small>ללמוד וללמד</small></div></a>
  <a class="btn btn-s sm" href="/#syllabus">לכל השיעורים</a>
</div></header>
<main class="wrap">
  <section class="top">
    <span class="tag">{MONTH[x['m']]}</span>
    <h1><small>שיעור {i} מתוך 12</small>{e(x['t'])}</h1>
    <p class="lead">{e(x['about'])}</p>
    <div class="out"><b>יוצאים עם:</b> {e(x['out'])}</div>
  </section>
  <section><h2>מה לומדים</h2>{ul(x['goals'])}</section>
  <details id="plan">
    <summary><span class="show">לראות את מערך השיעור המלא</span><span class="hide">לסגור את מערך השיעור</span></summary>
    <div class="plan">
      <section><h2>מהלך השיעור <small>90 דקות</small></h2><ol class="flow">{rows}</ol></section>
      <section><h2>מה מביאים</h2>{ul(x['prep'])}</section>
      <section><h2>בקשה לתרגול</h2><blockquote id="prompt">{e(x['prompt'])}</blockquote>
        <button class="btn btn-s sm" id="copy" type="button">להעתיק את הבקשה</button></section>
      <div class="three">
        <section><h3>טעות נפוצה</h3><p>{e(x['miss'])}</p></section>
        <section><h3>משימה לבית</h3><p>{e(x['home'])}</p></section>
        <section><h3>איך יודעים שהצלחנו</h3><p>{e(x['done'])}</p></section>
      </div>
      <section><h2>התאמה לסוג הכיתה</h2><ul>
        <li><b>כיתה גדולה (10):</b> תרגול בזוגות, ומציגים חלק מהתוצרים.</li>
        <li><b>כיתה קטנה (3–5):</b> כל אחד עובד על העסק שלו ומקבל תיקון אישי.</li>
        <li><b>אחד על אחד:</b> מדלגים על מה שכבר יודעים, והזמן הולך לתרגול.</li></ul></section>
    </div>
  </details>
  <div class="end">{prev}<a class="btn btn-p" href="/#join">להרשמה</a>{nxt}</div>
</main>
<footer>© 2027 אמיתי לוי יזמות בע״מ · ללמוד וללמד</footer>
<script>
const plan=document.getElementById('plan'), openPlan=()=>{{if(location.hash==='#plan')plan.open=true}};
openPlan();addEventListener('hashchange',openPlan);addEventListener('beforeprint',()=>plan.open=true);
document.getElementById('copy').addEventListener('click',async e=>{{
  try{{await navigator.clipboard.writeText(document.getElementById('prompt').textContent);e.target.textContent='הועתק ✓'}}
  catch{{getSelection().selectAllChildren(document.getElementById('prompt'));e.target.textContent='הטקסט מסומן, אפשר להעתיק'}}
}});
</script>
</body>
</html>
'''
    d = root/f'public/lessons/{i}'; d.mkdir(parents=True, exist_ok=True)
    (d/'index.html').write_text(page, 'utf-8')
print('built', len(L))
