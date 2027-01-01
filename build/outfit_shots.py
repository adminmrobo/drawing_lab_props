"""인형을 여섯 자리에서 찍어 assets/doll/, build/outfit_shots.json 을 만든다.
두 저장소를 나란히 둔 폴더에서 python3 -m http.server 8771 을 켠 뒤: python3 build/outfit_shots.py [큰 그림 폴더]"""
import sys,os,json,io,base64
from playwright.sync_api import sync_playwright as P
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); big=sys.argv[1] if len(sys.argv)>1 else None; os.makedirs(R+'/assets/doll',exist_ok=True); D={}
with P() as p:
    g=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']).new_page(viewport={'width':1280,'height':900})
    g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort()); g.goto('http://localhost:8771/drawing_lab_props/07_outfit_camera.html'); g.evaluate('OUTFIT.start()')
    for w in ['haru','sia','moa','teacher','doctor']:
        g.evaluate(f"OUTFIT.q.who='{w}';OUTFIT.q.set=OUTFIT.main('{w}');OUTFIT.show()"); g.wait_for_function('OUTFIT.ready()',timeout=90000); g.wait_for_timeout(500)
        for k in ['front','q45','side','back','high','low']:
            o=g.evaluate(f"(()=>{{let q=OUTFIT.q,c=OUTFIT.cams.{k};q.yaw=c[1];q.pitch=c[2];OUTFIT.show();let m=OUTFIT.make(q);VIEW.size=[1024,1536];redraw();let u=document.getElementById('gl').toDataURL();VIEW.size=null;return [u,{{name:c[0],vis:m.vis,part:m.part,hid:m.hid,shape:m.rows[8][2],text:m.text}}]}})()")
            im=Image.open(io.BytesIO(base64.b64decode(o[0].split(',')[1]))).convert('RGB'); im.resize((600,900),Image.LANCZOS).save(f'{R}/assets/doll/{w}_{k}.webp',quality=86,method=6); D[f'{w}_{k}']=o[1]
            if big: im.save(f'{big}/doll_{w}_{k}.png')
json.dump(D,open(R+'/build/outfit_shots.json','w'),ensure_ascii=False,indent=1); print(len(D))
