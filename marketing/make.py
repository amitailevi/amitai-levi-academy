#!/usr/bin/env python3
"""Draws every picture of the academy in one look: link previews, the flyer and one card for each audience.
Run: python3 marketing/make.py   Needs Chrome and playwright."""
import pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
face = (root/'public/amitai-levi.webp').as_uri()
fr = lambda t: f'<bdi dir="ltr"><b>{t}</b></bdi>'
DOC = {
 'morim': f'''<h4>דף עבודה: שברים, כיתה ד׳</h4><ol><li>דני אכל {fr("2/8")} מהפיצה ונועה אכלה {fr("3/8")}. איזה חלק אכלו יחד?</li><li>מה גדול יותר, {fr("1/3")} או {fr("1/5")}? הסבירו.</li><li>כתבו שבר ששווה ל־{fr("1/2")}.</li></ol><p class="yours"><b>נשאר לכם:</b> לפתור לבד ולוודא שהמפתח נכון.</p>''',
 'asakim': '''<h4>טיוטת תשובה ללקוחה</h4><small>רונית כתבה</small><p>שלום, כמה עולה לצבוע דירת 3 חדרים?</p><small>הטיוטה</small><p>שלום רונית, תודה שפנית. כמה מטרים הדירה? יש קירות שצריך לתקן?</p><p class="yours"><b>נשאר לכם:</b> לקבוע מחיר ומועד.</p>''',
 'mathilim': '''<h4>הודעה לוועד הבית</h4><small>הבקשה</small><p>כתוב הודעה קצרה ומנומסת: האור בקומה 2 לא עובד.</p><small>התשובה</small><p>שלום, האור בקומה 2 לא עובד. אפשר לטפל בזה השבוע? תודה רבה.</p><p class="yours"><b>נשאר לכם:</b> לוודא שהקומה נכונה ושהטון מתאים.</p>'''}
LOGO = '<div class="logo"><i>ל</i><span>אמיתי לוי<small>ללמוד וללמד</small></span></div>'
SITE = '<bdi dir="ltr">amitai-levi-academy.web.app</bdi>'
BY = 'בהפעלת אמיתי לוי יזמות בע״מ'
CSS = '''*{box-sizing:border-box;margin:0;padding:0}body{font:400 34px/1.45 "IBM Plex Sans Hebrew",Arial,sans-serif;color:#0b1930;background:#fff}
.page{position:relative;overflow:hidden;background:#fff}h1{font-weight:600;letter-spacing:-.012em;text-wrap:balance}
.logo{display:flex;align-items:center;gap:20px;font-weight:700;font-size:38px;line-height:1.15}.logo small{display:block;font-weight:400;font-size:27px;color:#50607a}
.logo i{position:relative;width:84px;height:84px;border-radius:50%;background:#1b50c8;color:#fff;display:grid;place-items:center;font:700 50px/1 inherit;font-family:inherit;font-size:50px;font-weight:700;font-style:normal;line-height:1;padding-bottom:8px}
.logo i::after{content:"";position:absolute;left:-2px;bottom:2px;width:24px;height:24px;border-radius:50%;background:#f285b5;border:4px solid #fff}
.doc{background:#fff;border:1.5px solid #c3cee0;padding:44px 48px 48px}.doc h4{font-weight:600;font-size:36px;padding-bottom:20px;margin-bottom:22px;border-bottom:1.5px solid #d5ddea}.doc ol{padding-right:42px}.doc li{padding:7px 6px 7px 0}.doc p{margin-bottom:16px}.doc small{font-size:27px;color:#50607a;display:block}
.doc .yours{background:#fcdcea;border-radius:6px;padding:20px 26px;margin:26px 0 0!important;text-wrap:balance}.doc b{font-weight:600}
.face{position:absolute;background:#040f24 center bottom/cover no-repeat url("FACE")}.mist{background:#f3f6fc}'''.replace('FACE', face)
def card(k, h, line):
    return 1080, 1350, f'''<div class="page mist" style="width:1080px;height:1350px;padding:70px 72px">{LOGO}<h1 style="font-size:78px;line-height:1.12;margin:56px 0 44px">{h}</h1><div class="doc" style="font-size:39px;padding:52px 54px 56px"><style>.doc h4{{font-size:41px!important}}.doc small{{font-size:31px!important}}</style>{DOC[k]}</div>
<div style="position:absolute;right:72px;left:72px;bottom:62px;display:flex;justify-content:space-between;align-items:end"><div><b style="font-weight:600;font-size:38px">{line}</b><br><span style="font-size:27px;color:#50607a">{BY}</span></div><b style="font-weight:600;color:#1b50c8;font-size:29px">{SITE}</b></div></div>'''
P = {
 'public/og.png': (1200, 630, f'''<div class="page" style="width:1200px;height:630px"><div class="face" style="left:0;top:0;width:480px;height:630px"></div><div style="position:absolute;right:64px;top:56px">{LOGO}</div><h1 style="position:absolute;right:64px;top:196px;width:640px;font-size:86px;line-height:1.08">קורסי AI מעשיים</h1><p style="position:absolute;right:64px;top:318px;width:600px;font-size:38px;color:#50607a">למורים, לעסקים ולמתחילים.<br>בראש העין ובדיגיטל.</p><p style="position:absolute;right:64px;bottom:50px;font-size:29px;color:#1b50c8;font-weight:600">השיעור הראשון בכל קורס דיגיטלי בחינם</p></div>'''),
 'public/og-teachers.png': (1200, 630, f'''<div class="page mist" style="width:1200px;height:630px"><div style="position:absolute;right:60px;top:54px">{LOGO}</div><h1 style="position:absolute;right:60px;top:206px;width:460px;font-size:88px;line-height:1.05">AI למורים</h1><p style="position:absolute;right:60px;top:320px;width:430px;font-size:36px;color:#50607a">דף עבודה לשיעור של מחר, עם מפתח תשובות.</p><p style="position:absolute;right:60px;bottom:54px;font-size:31px;color:#1b50c8;font-weight:600">השיעור הראשון בחינם</p><div class="doc" style="position:absolute;left:56px;top:52px;width:600px;font-size:28px;padding:34px 38px 36px">{DOC['morim']}</div></div>'''),
 'public/flyer.png': (1080, 1350, f'''<div class="page" style="width:1080px;height:1350px"><div class="face" style="left:0;top:0;width:1080px;height:560px;background:url('{face}') 90px 100%/600px no-repeat,linear-gradient(#03091a,#040f24)"></div>
<div style="position:absolute;right:64px;top:56px;color:#fff" class="w">{LOGO}</div><h1 style="position:absolute;right:64px;top:612px;width:950px;font-size:94px;line-height:1.06">קורס AI מעשי,<br>בקבוצה קטנה,<br>בראש העין.</h1>
<div style="position:absolute;right:64px;left:64px;top:950px;display:flex;justify-content:space-between;border-top:2px solid #0b1930;border-bottom:1.5px solid #d5ddea">{''.join(f'<div style="padding:28px 0 30px"><b style="font-weight:600;font-size:40px">{a}</b><br><span style="font-size:28px;color:#50607a">{b}</span></div>' for a, b in (('נפתח ב־4.1.2027', '12 מפגשים, בכל יום שני'), ('3 עד 5 משתתפים', 'ליווי צמוד'), ('למתחילים', 'בלי ידע מוקדם')))}</div>
<p style="position:absolute;right:64px;top:1130px;font-size:34px">למורים, לבעלי עסקים ולכל מי שמתחיל מאפס.</p>
<div style="position:absolute;right:64px;left:64px;bottom:56px;display:flex;justify-content:space-between;align-items:end;font-size:28px;color:#50607a"><span>Brain Embassy, המלאכה 16, ראש העין<br>{BY}</span><b style="font-weight:600;color:#1b50c8;font-size:31px">{SITE}</b></div></div><style>.w .logo small{{color:#c3cfe4}}.w .logo i::after{{border-color:#040f24}}</style>'''),
 'marketing/card-morim.png': card('morim', 'מורים: דף עבודה לשיעור של מחר', 'השיעור הראשון בחינם'),
 'marketing/card-asakim.png': card('asakim', 'בעלי עסקים: מהודעה של לקוח להצעת מחיר', 'השיעור הראשון בחינם'),
 'marketing/card-mathilim.png': card('mathilim', 'מתחילים: משימה אחת מהיום־יום', 'השיעור הראשון בחינם')}
if __name__ == '__main__':
    tmp = root/'marketing/.tmp.html'
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        for name, (w, h, body) in P.items():
            tmp.write_text(f'<!DOCTYPE html><html lang="he" dir="rtl"><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Hebrew:wght@400;500;600;700&display=swap" rel="stylesheet"><style>{CSS}</style>{body}</html>', 'utf-8')
            g = b.new_page(viewport={'width': w, 'height': h}); g.goto(tmp.as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(700)
            over = g.evaluate('''()=>{const P=document.querySelector('.page').getBoundingClientRect();return [...document.querySelectorAll('.page *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>P.right+1||r.left<P.left-1||r.bottom>P.bottom+1)}).length}''')
            g.screenshot(path=str(root/name)); print(name, 'outside:', over)
        b.close()
    tmp.unlink()
