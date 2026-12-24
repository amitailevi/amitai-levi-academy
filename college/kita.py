"""Turns the 12 public teacher plans into a student classroom (private JSON)."""
import json,re
from bs4 import BeautifulSoup
P='/home/claude/academy/public/lessons/%d/index.html'; out=[]
t=lambda e:re.sub(r'\s+',' ',e.get_text(' ',strip=True)).replace(' :',':') if e else ''
for n in range(1,13):
    s=BeautifulSoup(open(P%n,encoding='utf-8').read(),'html.parser').main
    sec={}
    for x in s.find_all('section',recursive=False):
        h=x.find('h2')
        if h: sec[t(h).split(':')[0].split(' לתלמיד')[0].rstrip(' 0123456789')]=x
    li=lambda k:[t(i) for i in sec[k].find_all('li')] if k in sec else []
    qa=lambda k:[[t(i.b),t(i.span).replace('כיוון: ','')] for i in sec[k].find_all('li')]
    h1=s.h1; [z.extract() for z in h1.find_all('small')]
    L={'title':t(h1),'goal':t(s.find('p',class_='lead')),'out':t(s.find('dl',class_='facts').find_all('dd')[-1]),'goals':li('מטרות'),
       'terms':[[t(d.dt),t(d.dd)] for d in sec['מושגים'].find_all('div')],'bring':[t(i) for i in s.find('section',class_='three').div.find_all('li')],'parts':[],'home':''}
    for st in sec['מהלך המפגש'].ol.find_all('li',recursive=False):
        ph=t(st.find(class_='ph'))
        if not ph: continue
        if ph=='סיכום':
            for p in st.find_all('p'):
                if 'משימה לבית' in t(p): L['home']=t(p).replace('משימה לבית:','').strip()
        if ph in('פתיחה','סיכום'): continue
        ok=st.find('p',class_='ok'); lst=st.find(['ul','ol'])
        L['parts'].append({'kind':ph,'title':t(st.h3) or ph,'items':[t(i) for i in lst.find_all('li')] if lst else [t(p) for p in st.find_all('p') if p is not ok],'ok':t(ok).replace('סימן להצלחה:','').strip()})
    L['ask']=qa('שאלות מנחות'); L['prompt']=s.find(id='prompt').get_text()
    ap=s.find('section',class_='apx'); L['apx']={'title':t(ap.h2).replace('נספח:','').strip(),'items':[t(i) for i in ap.find_all('li')] or [t(r) for r in ap.find_all('tr')] or [t(p) for p in ap.find_all('p')],'rows':[[t(c) for c in r.find_all(['th','td'])] for r in ap.find_all('tr')]} if ap else None
    L['sheet']=[t(b) for b in s.find('section',class_='sheet').find_all('b')]
    L['rub']=[t(r.td) for r in sec['הערכה'].find_all('tr') if r.td]
    out.append(L)
json.dump(out,open('src/kita.json','w'),ensure_ascii=False,indent=1)
for l in out: print(l['title'],'|',l['out'],[p['kind'] for p in l['parts']],len(l['ask']),len(l['sheet']),len(l['rub']),l['apx'] and (l['apx']['title'],len(l['apx']['items'])),bool(l['home']))
print(json.dumps(out[6],ensure_ascii=False)[:3500])
import collections; print(re.findall(r'[^"]*(?:המורה|כל זוג|הכיתה|שותף|זוגות)[^"]*',json.dumps([p for l in out for p in l['parts']],ensure_ascii=False)))
R=[('המורה מראה, הכיתה מנחה','רואים איך עושים, ועושים יחד'),('כל זוג מקבל את 12 המשימות מהנספח.','עוברים על 12 המשימות שלמטה, לבד או עם חבר.'),('כל זוג מציג משימה אחת שהתווכח עליה.','בוחרים משימה אחת שהתלבטתם עליה וכותבים למה.'),('מוסיפים חלק אחד בכל פעם ומריצים שוב. הכיתה אומרת מה השתפר.','מוסיפים חלק אחד בכל פעם ומריצים שוב. כותבים מה השתפר.'),('כל זוג מקבל את חמש הבקשות החלשות מהנספח.','לוקחים את חמש הבקשות החלשות שלמטה.'),('מתקנים שני משפטים ידנית מול הכיתה.','מתקנים שני משפטים ידנית.'),('קוראים בקול לשותף. הוא מסמן','קוראים בקול לחבר או לעצמכם, ומסמנים'),('מנסחים שאלה ומקבלים אישור מהמורה שהיא צרה.','מנסחים שאלה ובודקים שהיא צרה: אפשר לענות עליה במשפט.'),('כל זוג מנקה את הטבלה בעזרת AI.','מנקים את הטבלה שלמטה בעזרת AI.'),('מגיעים לסכום ומשווים עם זוג אחר.','מגיעים לסכום ומשווים לתשובה שבסימן ההצלחה.'),('כל זוג מקבל הזמנה מהנספח.','בוחרים הזמנה אחת מהרשימה שלמטה.'),('מצלמים בזוגות: אור','מצלמים: אור'),('בודקים שאלה שאין לה תשובה, ומתקנים את ההוראות מול הכיתה.','בודקים שאלה שאין לה תשובה, ומתקנים את ההוראות.'),('המורה מוציא שלב אחד. מה נשבר?','מוציאים שלב אחד. מה נשבר?'),('המורה מציג פרויקט משלו ב־4 דקות, כולל תקלה מתוכננת.','בונים הצגה של 4 דקות, ומתכננים מה עושים אם משהו נתקע.'),('הכיתה ממלאת עליו מחוון.','עוברים על הפרויקט עם המחוון שלמטה.'),('בוחרים שותף מהכיתה','בוחרים חבר'),('שותף ותיק תוצרים','חבר לבדיקה ותיק תוצרים'),('עם שותף','עם חבר'),('לשותף','לחבר'),('השותף','החבר'),('שותף','חבר'),('מקבל אישור מהמורה','בודק'),('הזוג יודע','אתם יודעים'),('לתלמיד שלושה','יש לכם שלושה'),('לכל תלמיד תוכנית כתובה','יש לכם תוכנית כתובה'),('התלמידים רואים','רואים'),('מהנספח','שלמטה')]
s=json.dumps(out,ensure_ascii=False)
for a,b in R: s=s.replace(a,b)
json.dump(json.loads(s),open('src/kita.json','w'),ensure_ascii=False,indent=1)
print('LEFT',set(re.findall(r'[^"]*(?:המורה|מורה |כל זוג|הכיתה|זוגות|תלמיד|כל צוות|קבוצה)[^"]*',s)))
print(json.dumps(json.loads(s)[11]['parts'],ensure_ascii=False))
print([ (i['title'],i['home'],i['bring']) for i in json.loads(s)])
D=json.loads(s); L=D[11]; L['goal']='מציגים פתרון למשימה אמיתית שלכם, בודקים אותו לפי מחוון ויוצאים עם תוכנית המשך.'
L['parts'][1]={'kind':'תרגול','title':'ההצגה שלי, 4 דקות','items':['הסדר: הבעיה (30 שניות), מה עשיתי קודם (30), הדגמה (שתי דקות), מה השתנה (30), מה הלאה (30).','מקליטים את עצמכם בטלפון, או מציגים לאדם אחד.','נותנים לעצמכם ציון לפי המחוון שלמטה.','מתקנים דבר אחד ומציגים שוב.'],'ok':'מי ששמע מצליח לומר במשפט מה הבעיה ומה הפתרון.'}
L['parts'][2]={'kind':'תרגול','title':'לבקש משוב','items':['שולחים את ההקלטה או את צילומי המסך לשני אנשים.','מבקשים משפט אחד מכל אחד: מה ברור, ומה כדאי לשפר.','כותבים תודה ולא מתווכחים.'],'ok':'יש לכם שני משובים כתובים.'}
L['parts'][4]['kind']='תרגול'; L['parts'][4]['title']='תוכנית ל־30 יום'; L['parts'][4]['items'][0]='מסיימים את התיקון האחרון בפרויקט.'
L['parts'][3]['items'][3]='מי שרוצה להטמיע AI אצל אחרים יכול להמשיך לשלב ב׳.'
s=json.dumps(D,ensure_ascii=False)
for a,b in [('כל תלמיד הוא שלב, לפי תרחיש שלמטה.','כותבים כל שלב על פתק, לפי תרחיש שלמטה, ומסדרים על השולחן.'),('צלם את לוח הכיתה ובקש','צלם דף כתוב ביד ובקש'),('מציגים שתי דקות בקבוצה של שלושה.','מציגים שתי דקות לאדם אחד, או מקליטים את עצמכם.')]: assert a in s,a; s=s.replace(a,b)
json.dump(json.loads(s),open('src/kita.json','w'),ensure_ascii=False,indent=1)
