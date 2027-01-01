"""여섯 언어 점검. 포트 8771(두 저장소를 나란히 둔 폴더)을 켠 뒤 실행"""
import sys
from playwright.sync_api import sync_playwright as P
F=['index','01_haru','02_sia','03_moa','04_doctor','05_teacher','06_studio','07_outfit_camera']; bad=0
HAN="""()=>{let o=[];let w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){let n=w.currentNode,p=n.parentElement;if(/[가-힣]/.test(n.data)&&!['SCRIPT','STYLE'].includes(p.tagName)&&!/^한국어$/.test(n.data.trim()))o.push(n.data.trim().slice(0,40))}document.querySelectorAll('[alt],[aria-label],[placeholder],[title]').forEach(e=>['alt','aria-label','placeholder','title'].forEach(a=>{let v=e.getAttribute(a);if(v&&/[가-힣]/.test(v)&&!/^한국어$/.test(v))o.push(a+':'+v.slice(0,40))}));return o}"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for L in sys.argv[1:] or ['en','zh','ja','ru','uz','vi']:
        for w in (390,1280):
            for f in F:
                g=b.new_page(viewport={'width':w,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:150])); g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
                g.goto(f'http://localhost:8771/drawing_lab_props/{f}.{L}.html'); g.wait_for_timeout(250); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager');document.querySelectorAll('details').forEach(d=>d.open=true)"); g.wait_for_timeout(350)
                if f[:2]=='06':
                    s=lambda i,v:g.evaluate(f"(()=>{{let e=document.getElementById('{i}');e.value={v};e.dispatchEvent(new Event('input'))}})()"); s('yaw',60); s('yaw',0); s('lit',35); s('pit',10); s('siz',38); s('px',33); n=g.evaluate("document.querySelectorAll('.mis .ok').length")
                    if n!=3: bad=1; print(L,w,'6장 미션',n)
                if f[:2]=='07':
                    g.evaluate('OUTFIT.start()'); g.wait_for_function('OUTFIT.ready()',timeout=90000); ck=lambda i,v:g.evaluate(f"document.querySelector('#{i} [data-v=\"{v}\"]').click()"); s=lambda i,v:g.evaluate(f"(()=>{{let e=document.getElementById('{i}');e.value={v};e.dispatchEvent(new Event('input'))}})()")
                    s('of-pitch',-20); ck('of-who','moa'); s('of-pitch',0); s('of-yaw',90); ck('of-who','sia'); s('of-yaw',110); ck('of-who','doctor'); ck('of-shot','bust'); s('of-yaw',45); g.wait_for_function('OUTFIT.ready()',timeout=90000); n=g.evaluate("document.querySelectorAll('#of-mis .ok').length")
                    if n!=4: bad=1; print(L,w,'7장 미션',n)
                    g.wait_for_timeout(800)
                g.evaluate("document.querySelectorAll('.quiz .opts button').forEach(b=>b.click())")
                o=g.evaluate('document.documentElement.scrollWidth-innerWidth'); im=g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)"); h=g.evaluate(HAN); lk=g.evaluate(f"[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!/lang=ko/.test(h)&&/^[0-9a-z_]+\\.html/.test(h))")
                if o>0 or er or im or h or lk: bad=1; print(L,w,f,'넘침',o,er,im,list(dict.fromkeys(h))[:6],lk[:4])
                if f in('07_outfit_camera','index','04_doctor'): g.screenshot(path=f'/tmp/sh_{L}_{w}_{f}.png',full_page=True)
                g.close()
    b.close()
print('문제 있음' if bad else '모두 통과')
