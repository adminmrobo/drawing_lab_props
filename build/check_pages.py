"""python3 -m http.server 8770 을 켠 뒤 실행: 가로 넘침, 오류, 깨진 그림, 촬영대 미션"""
from playwright.sync_api import sync_playwright as P
F=['index','01_haru','02_sia','03_moa','04_doctor','05_teacher','06_studio']
with P() as p:
    b=p.chromium.launch(); bad=0
    for w in(390,1280):
        for f in F:
            g=b.new_page(viewport={'width':w,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:150]))
            g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
            g.goto(f'http://localhost:8770/{f}.html'); g.wait_for_timeout(300)
            g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(300)
            o=g.evaluate("document.documentElement.scrollWidth-innerWidth"); im=g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)")
            kg=g.evaluate("document.querySelector('#kg-mount').children.length"); ex=g.evaluate("document.querySelector('#export-mount').children.length")
            an=g.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>a.hash.length>1&&!document.querySelector(a.hash)).length")
            if o>0 or er or im or not kg or not ex or an: bad=1; print(w,f,o,er,im,kg,ex,an)
            if f=='06_studio':
                s=lambda i,v:g.evaluate(f"(()=>{{let e=document.getElementById('{i}');e.value={v};e.dispatchEvent(new Event('input'))}})()")
                a=g.evaluate("document.querySelectorAll('.mis .ok').length"); s('yaw',60); s('yaw',0); s('lit',35); s('siz',38); s('px',33)
                n=g.evaluate("document.querySelectorAll('.mis .ok').length"); print('미션',a,'->',n); s('yaw',35); s('siz',56); s('px',50); g.wait_for_timeout(100); g.screenshot(path=f'/tmp/st{w}.png')
            if f=='04_doctor': g.screenshot(path=f'/tmp/doc{w}.png',full_page=True)
            if f=='index' and w==1280: g.screenshot(path='/tmp/ix.png',full_page=True)
            g.close()
    print('문제 있음' if bad else '통과')
