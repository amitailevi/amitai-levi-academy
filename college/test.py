# the one digital course, the home page and every link. Run from this folder, with the site on http://localhost:8131
from playwright.sync_api import sync_playwright
import json,re,glob,urllib.parse
S=json.load(open('secrets.json'));C=json.load(open('courses.json'));K=json.load(open('src/kita.json'));X=json.load(open('src/kita_extra.json'));B='http://localhost:8131';PAY='93ca042b-3907-4f53-8222-826d191165a2'
SRC={c['id']:json.load(open(f'src/{c["id"]}.json')) for c in C}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); cx=b.new_context(viewport={'width':390,'height':844}); g=cx.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    # nothing paid is readable without a code
    leak=[]
    for c in C:
        t=cx.request.get(f'{B}/kurs/{c["id"]}/').text(); leak+=[c['id'] for l in SRC[c['id']][1:] if l['learn'][0][:40] in t]
    t=cx.request.get(B+'/kita/').text(); leak+=['kita' for l in X[1:] if l['story'][:25] in t]; print('leaks',leak)
    # every buy button goes to the one checkout
    bad=[]
    for u in ('/kurs/','/kita/')+tuple(f'/kurs/{c["id"]}/' for c in C):
        g.goto(B+u); g.wait_for_timeout(300); L=[h for h in g.eval_on_selector_all('a[href*="icredit"]','a=>a.map(x=>x.href)')]; bad+=[(u,h) for h in L if PAY not in h]; print(u,len(L),'checkout links |',re.findall(r'\d+ ₪',g.inner_text('main'))[:4])
    print('other checkouts:',bad)
    g.goto(B+'/kita/?k=wrong'); g.wait_for_timeout(400); print('wrong code:',g.inner_text('#msg')[:40],'| extras',g.is_visible('#also'))
    g.goto(B+'/kurs/teachers/'); g.wait_for_timeout(300); print('teachers before paying: buy box',g.is_visible('#buybox'))
    # what a buyer gets
    g.goto(B+'/kita/?k='+S['kita']+'?Token=1'); g.wait_for_timeout(600); print('after paying:',g.inner_text('#msg')[:60].replace('\n',' '),'| extras',g.is_visible('#also'),'| buy',g.is_visible('#hero'),'|',g.url[-6:])
    g.screenshot(path='/home/claude/work/paid.png')
    for i,l in enumerate(K): g.click(f'#steps button >> nth={i}'); assert g.inner_text('#view h2')==l['title'],i
    for c in C:
        g.goto(B+'/kita/'); g.wait_for_timeout(300); g.click(f'#also a[href="/kurs/{c["id"]}/"]'); g.wait_for_timeout(500)
        for i,l in enumerate(SRC[c['id']]):
            g.click(f'#steps button >> nth={i}'); assert g.inner_text('#view h2')==l['title']
            for n,q in enumerate(l['check']): g.click(f'fieldset >> nth={n} >> button >> nth={q["answer"]}')
        print(' ',c['id'],'open, 6 lessons | buy box',g.is_visible('#buybox'),'| finish',g.locator('.fin').count())
    d=b.new_context().new_page(); d.goto(B+'/kurs/all/?k='+S['all']); d.wait_for_timeout(500); print('old bundle link still opens:',d.is_visible('#l'))
    # home page
    h=b.new_context(viewport={'width':1366,'height':800}).new_page(); h.on('pageerror',lambda x:e.append(str(x))); h.goto(B+'/')
    h.click('#sadna .btn'); print('from workshop:',h.input_value('#t')); h.click('#ours .btn'); print('from course:',h.input_value('#t'))
    h.click('form .btn'); print('empty:',h.inner_text('#msg'),h.evaluate('document.activeElement.id')); h.fill('#n','דנה לוי'); h.evaluate("window.open=u=>{window.__u=u}"); h.click('form .btn'); print(urllib.parse.unquote(h.evaluate('window.__u')).replace('\n',' / '))
    # every internal link and anchor
    seen={};broken=[];pages=[f.replace('/tmp/site3','').replace('index.html','') for f in glob.glob('/tmp/site3/**/index.html',recursive=True)]
    for u in pages:
        g.goto(B+u)
        for x in set(g.eval_on_selector_all('a[href]','a=>a.map(x=>x.href)')):
            if not x.startswith(B): continue
            path,_,frag=x[len(B):].partition('#')
            if path not in seen: seen[path]=cx.request.get(B+path)
            if seen[path].status!=200: broken.append((u,x))
            elif frag and not re.search(rf'id="{re.escape(frag)}"',seen[path].text()): broken.append((u,'#'+frag))
    print(len(pages),'pages, broken:',broken,'| page errors:',e); b.close()
txt=''.join(open(f,encoding='utf8',errors='ignore').read() for f in glob.glob('/tmp/site3/**/*',recursive=True) if f.endswith(('.html','.css','.xml','.txt')))
print('codes in the site files:',any(v in txt for v in S.values()))
