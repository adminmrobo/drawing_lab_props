# -*- coding: utf-8 -*-
"""소품 특집 빌드: python3 build/build.py → 목차, 1~5장, 6장(촬영대), 7장(착장 촬영대), docs/image_requests/jobs.jsonl
그림 assets/img/<키>.webp 가 있으면 그림을 먼저 보이고 가이드 선은 아래에 둔다. 없으면 가이드 선만 보인다."""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import WHO, P, CH
import guides
from results import NOTES, REDO
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E=html.escape
SITE='https://adminmrobo.github.io/drawing_lab_props/'; REPO='https://github.com/adminmrobo/drawing_lab_props'
S1='https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/'; L15='https://adminmrobo.github.io/drawing_lab_15/'
ENG='https://adminmrobo.github.io/drawing_lab_engine_part01/'
AU='https://adminmrobo.github.io/who_am_i/who_am_i.html'; CR='https://github.com/adminmrobo/fruitfly-lab-expressions'
SER='드로잉 연구실 · 소품 특집'; DATE='2027-01-01'; VER='v1.4'
NM=dict(doctor='박사',haru='하루',sia='시아',moa='모아',teacher='작화선생',jupanbot='주판봇',fruitfly='초파리 연구원',x1='X1',x2='X2',x3='X3')
CL=dict(doctor='doc',haru='asst',sia='sia',moa='moa',teacher='tea',jupanbot='robo',fruitfly='fly',x1='x',x2='x',x3='x')
FACE=dict(haru=('haru','e01'),sia=('sia','e13'),moa=('moa','e12'),doc=('doctor','e13'),tea=('teacher','e01'))
V=[('base','기준','눈높이에서 똑바로, 고른 빛'),('cam','카메라 구도','카메라만 옮기기'),('emph','강조 구도','화면 배치와 초점만 바꾸기'),('light','빛의 명암','빛만 바꾸기')]
ORD=['haru','sia','moa','doc','tea']
def face(k,e): return f'<img src="assets/chars/{k}_{e}.webp" alt="{NM[k]}" width="96" height="96" loading="lazy">'
def talk(L): return '<div class="talk">'+''.join(f'<div class="line{" r" if k in ("haru","sia","moa","teacher") else ""}">{face(k,e)}<div class="bub"><b style="color:var(--c-{CL[k]})">{NM[k]}</b>{E(t)}</div></div>' for k,e,t in L)+'</div>'
CSS='''<style>:root{--c-tea:#35507a}.room{scroll-margin-top:64px}.four{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:14px 0}@media(max-width:720px){.four{grid-template-columns:minmax(0,1fr)}}
.four article{border:1px solid #d5dbe2;border-radius:16px;overflow:hidden;background:#fff;min-width:0}.four img{display:block;width:100%;height:auto}.four .tx{padding:10px 14px 12px}.four h4{margin:0 0 2px;font-size:18px}.four p{margin:0 0 6px}.four summary{cursor:pointer;min-height:44px;line-height:44px;font-weight:700}.four .promptbox{margin:0}.four pre{max-height:240px;overflow:auto}
.got{background:#eef5ff;border-left:4px solid #3b6fc4;padding:6px 10px;border-radius:6px}.fa{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:14px 0}.fa figure{margin:0;border:1px solid #d5dbe2;border-radius:14px;overflow:hidden;background:#fff}.fa img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:contain}.fa figcaption{padding:8px 12px}@media(max-width:800px){.fa{grid-template-columns:repeat(2,minmax(0,1fr))}}
.lg{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:15px;margin:8px 0}.lg i{display:inline-block;width:20px;height:6px;border-radius:3px;margin-right:6px;vertical-align:middle}.lg i.d{width:12px;height:12px;border-radius:50%}
.mini{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}.mini a{border:1px solid #d5dbe2;border-radius:14px;overflow:hidden;text-decoration:none;color:inherit;background:#fff}.mini img{display:block;width:100%;height:auto}.mini span{display:block;padding:6px 10px 10px;font-weight:700}
.stu{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:18px;align-items:start}@media(max-width:860px){.stu{grid-template-columns:minmax(0,1fr)}}.stu svg{width:100%;height:auto;display:block;border:1px solid #d5dbe2;border-radius:14px;background:#fff}.stu label{display:block;font-weight:700;margin:6px 0}.stu input[type=range]{width:100%;height:36px}.seg{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0}.seg button{min-height:44px;padding:0 14px;border-radius:10px;border:1px solid #b9c3cf;background:#fff;font:inherit;cursor:pointer}.seg button[aria-pressed=true]{background:#0b6f6b;color:#fff;border-color:#0b6f6b}.mis li.ok{color:#13733a;font-weight:700}</style>'''
LG='<div class="lg"><span><i style="background:#0b8f8a"></i>틀과 기준선</span><span><i style="background:#b5179e"></i>카메라와 눈길</span><span><i class="d" style="background:#d6302b"></i>눈이 먼저 가는 곳</span><span><i style="background:#d99a00"></i>빛의 방향</span></div>'
def head(t,d,path,links):
    og='assets/img/cover.webp' if os.path.exists(ROOT+'/assets/img/cover.webp') else 'assets/chars/doctor_e13.webp'
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t)}</title><meta name="description" content="{E(d)}"><meta property="og:type" content="article"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:image" content="{SITE}{og}"><meta property="og:url" content="{SITE}{path}"><meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/lab.css">{CSS}</head><body data-root=""><div id="prog"></div>
<nav class="top"><div class="row"><a class="logo" href="index.html">드로잉 연구실 <i>소품 특집</i></a><div class="links">{"".join(f'<a href="{h}">{E(x)}</a>' for h,x in links)}</div></div></nav>
'''
REFS=[dict(id='lambert_1760',title='Photometria (Lambert’s cosine law)',author='Johann Heinrich Lambert',year=1760,note='2장: 면의 밝기 = cos(각도)'),
      dict(id='fresnel_reflection',title='Law of reflection (들어온 각 = 나간 각)',author='기하광학의 기본 법칙',year=0,note='6장: 렌즈 반사가 보이는 각도')]
def foot():
    nav=' · '.join(['<a href="index.html">목차</a>']+[f'<a href="{WHO[w]["file"]}">{WHO[w]["no"]}장 {WHO[w]["name"]}</a>' for w in ORD]+['<a href="06_studio.html">6장 촬영대</a>','<a href="07_outfit_camera.html">7장 착장 촬영대</a>',f'<a href="{REPO}">저장소</a>'])
    return f'''<footer><div class="wrap"><h3>출처와 안내</h3><p>면의 밝기는 람베르트의 코사인 법칙(1760), 렌즈 반사는 반사의 법칙(들어온 각 = 나간 각)을 따랐습니다. 화면을 셋으로 나누는 법은 널리 쓰이는 길잡이이며 꼭 지켜야 하는 규칙은 아닙니다.</p>
<p>가이드 선은 방향을 보이는 약도입니다. 각도, 크기, 점수는 원리를 보이기 위한 예시값이며, 평가단 점수는 실제 그림을 평가한 값이 아닙니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CR}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AU}">저자 소개</a> · {DATE} · {VER}</p><p>{nav}</p></div></footer><script src="assets/panels.js"></script>'''
def kg(page,nodes,edges):
    N=[dict(id='lab:'+i,type=t,label=dict(ko=k,en=e),page=page,anchor=a,definition=dict(ko=d),source='lab:work/drawing_lab_props') for i,t,k,e,a,d in nodes]
    J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
    ld={"@context":{"@vocab":"urn:lab:","skos":"http://www.w3.org/2004/02/skos/core#","schema":"https://schema.org/"},"@graph":[{"@id":"urn:"+n["id"],"@type":n["type"],"skos:prefLabel":[{"@value":n["label"]["ko"],"@language":"ko"},{"@value":n["label"]["en"],"@language":"en"}],"skos:definition":n["definition"]["ko"],"schema:url":SITE+page+n["anchor"]} for n in N]}
    refs=[dict(r,year=r['year'] or '') for r in REFS]
    return f'''<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지에서 찾아보기</h2><p class="muted">이 페이지의 개념과 방법을 모았습니다. 검색하고 본문으로 돌아갈 수 있습니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 — 이 페이지 내용을 파일로 받기</h2><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(dict(version='1.3',page=page,series=SER,nodes=N,edges=[dict(s='lab:'+a,p=p,o='lab:'+b) for a,p,b in edges]))}</script><script type="application/ld+json" id="kg-ld">{J(ld)}</script><script type="application/json" id="refs-csl">{J(refs)}</script><script type="application/json" id="page-meta">{J(dict(title=page,series=SER,creator=[dict(name='안상선',role='author',affiliation='(주)M-Robo')],date=DATE,version=VER,license='캐릭터·그림 무단 사용 금지'))}</script>
'''
def prompts(w,pr):
    W=WHO[w]; k=pr[0]; tail=f"The {W['human']} is an adult, about 7 heads tall.\nNo text, letters, numbers or logos in the image."
    if k=='doc_round': base="Same image (reference image 1). Change only: the glasses. Replace the teal rectangular glasses with "+pr[5].replace('thin dark metal round frames','thin dark metal round-framed glasses')+". Remove the teal frames completely. His expression is calm and neutral. Keep the same framing, face, hair, clothes and light."
    else: base=f"""Illustration, wide 3:2, close-up of one accessory.
Style: clean anime illustration with crisp line art, two-tone cel shading and a visible material texture, in the same art style as reference image 1. Reference image 2 is only for the design of the clothes and accessories; do not copy its drawing style or its multi-view layout.
Person: {W['who']}. Clothes and accessories exactly as in the reference images: {W['wear']}.
Framing: {pr[4]}. This area fills most of the picture.
Main subject: {pr[5]}.
Camera: at the same height as the subject, straight on. Light: soft even daylight from the front.
Background: plain white.
One single picture, one person, no panels. {tail}"""
    cm,em,li=pr[6],pr[7],pr[8]
    out=[base,f"Same image (reference image 1). Change only: the camera position. {cm[1]} Keep the same {W['human']}, accessory, clothes, colors and light. {tail}",f"Same image (reference image 1). Change only: the framing and the focus. {em[1]} Keep the same {W['human']}, accessory, clothes, colors and light. {tail}",f"Same image (reference image 1). Change only: the light. {li[1]} Keep the same {W['human']}, accessory, clothes, camera and framing. {tail}"]
    return [redo_prompt(w,pr,v) if f'{k}_{v}' in REDO else q for (v,_,_),q in zip(V,out)]
def redo_prompt(w,pr,v):
    W=WHO[w]; h=W['human']; fr=pr[4] or P['doc'][0][4].replace('the teal-framed rectangular glasses','the thin round glasses')
    if pr[0]=='doc_round' and v=='base': ch="Replace the teal rectangular glasses with "+pr[5].replace('thin dark metal round frames','thin dark metal round-framed glasses')+". Remove the teal frames completely. His expression is calm and neutral."
    else:
        ch=pr[dict(cam=6,emph=7,light=8)[v]][1]
        if v=='cam': ch='Move the camera, not the object. '+ch+' The whole scene, including the body and clothes around the accessory, is seen from this new camera position. The accessory keeps its real size and shape.'
    keep=dict(base='Keep the same camera, framing, face, hair, clothes and light',cam='Keep the same accessory, clothes, colors and light',emph='Keep the same accessory, clothes, colors and light',light='Keep the same accessory, clothes, camera and framing')[v]
    return f"""Redraw reference image 1 as a wide 3:2 close-up with one change only.
Change: {ch}
This stays a close-up of the accessory. Reference image 1 shows a {fr.replace('close-up of ','close-up of ',1)}. Do not zoom out and do not show the whole {h}; the accessory stays the largest thing in the picture.
{keep}. Same clean anime line art and two-tone cel shading as reference image 1. Plain white background.
One single picture, no panels. Anatomy is natural and every arm is connected to the body.
No text, letters, numbers or logos in the image."""
def changed(pr):
    return ['이 그림을 출발점으로 삼습니다. 나머지 세 장은 여기서 하나만 바꿉니다.' if pr[0]!='doc_round' else '청록 사각 안경의 기준 그림에서 안경만 바꿉니다. 그래서 두 안경을 바로 비교할 수 있습니다.',pr[6][0],pr[7][0],pr[8][0]]
def res(k):
    if k in NOTES: return f'<p class="got"><b>실제 결과</b> {E(NOTES[k])}</p>'
    return '<p class="hint">완성 그림 준비 중 · 지금은 가이드 선입니다.</p>' if k in REDO else ''
def art(key,alt):
    g=f'<img src="assets/guide/{key}.svg" alt="{E(alt)} 가이드 선" width="600" height="400" loading="lazy">'
    if os.path.exists(f'{ROOT}/assets/img/{key}.webp'): return f'<img src="assets/img/{key}.webp" alt="{E(alt)}" width="1200" height="800" loading="lazy"><details class="tx"><summary>가이드 선 보기</summary>{g}</details>'
    return g
def chapter(w):
    W,C=WHO[w],CH[w]; ps=P[w]; i=ORD.index(w); nx=(WHO[ORD[i+1]]['file'],f"{i+2}장 {WHO[ORD[i+1]]['name']}의 소품") if i<4 else ('06_studio.html','6장 소품 촬영대')
    pv=(WHO[ORD[i-1]]['file'],f"{i}장 {WHO[ORD[i-1]]['name']}의 소품") if i else ('index.html','목차')
    s=head(f"{W['no']}장 {C['title']} — {SER}",C['lead'],W['file'],[(f'#{p[0]}',p[1]) for p in ps]+[('#num','숫자로 보기'),('#judge','평가')])
    s+=f'''<header class="hero"><div class="wrap"><span class="kicker">{W['no']}장 · 모델 {W['name']}</span><h1>{E(C['title'])}</h1><p class="lead">{E(C['lead'])}</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AU}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(C['talk'])}<p>소품마다 <b>기준 → 카메라 구도 → 강조 구도 → 빛의 명암</b> 순서로 봅니다. 한 번에 하나만 바꾸므로, 무엇 때문에 달라졌는지 바로 알 수 있습니다.</p>{LG}</div></section>
'''
    for n,pr in enumerate(ps,1):
        pm,ch=prompts(w,pr),changed(pr); cards=''
        for (v,h,sub),t,q in zip(V,ch,pm):
            first='' if v=='base' and pr[0]!='doc_round' else '<p class="hint">'+('청록 사각 안경 기준 그림' if v=='base' else '기준 그림')+('을 첨부하고 넣습니다.</p>' if f'{pr[0]}_{v}' in REDO else '을 만든 대화에 이어서 넣습니다.</p>')
            cards+=f'<article>{art(pr[0]+"_"+v,pr[1]+" "+h)}<div class="tx"><h4>{h}</h4><p class="muted">{sub}</p><p>{E(t)}</p>{res(pr[0]+"_"+v)}<details><summary>프롬프트</summary>{first}<div class="promptbox"><pre>{E(q)}</pre><button type="button" class="btn copybtn">복사하기</button> <span class="hint"></span></div></details></div></article>'
        s+=f'''<section class="room" id="{pr[0]}"><div class="wrap"><div class="roomno">{W['no']}장 · 소품 {n}</div><h2>{E(pr[1])}</h2><p><b>재질</b> {E(pr[2])}. {E(pr[3])}</p><div class="four">{cards}</div><div class="box"><b>결과에서 확인할 것</b><ul>{''.join(f'<li>{E(x)}</li>' for x in pr[9])}</ul></div></div></section>
'''
    N=C['num']; q=C['quiz']; a,b=C['score']
    s+=f'''<section class="room" id="num"><div class="wrap"><div class="roomno">{W['no']}장 · 숫자로 보기</div><h2>{E(N[0])}</h2><div class="box"><p>{E(N[1])}</p><ul>{''.join(f'<li>{E(x)}</li>' for x in N[2])}</ul><p><b>식으로 쓰면</b> {E(N[3])}</p></div>
<div class="quiz" data-ans="{q[2]}"><div class="qq">확인 퀴즈 — {E(q[0])}</div><div class="opts">{''.join(f'<button type="button">{E(o)}</button>' for o in q[1])}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(q[3])}</span><span class="qno" hidden>{E(q[4])}</span></div></div></section>
<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>누가 {W['name']}의 소품을 더 잘 살렸나</h2><div class="tbl"><table><thead><tr><th>항목</th><th>주판봇</th><th>초파리 연구원</th></tr></thead><tbody>{''.join(f'<tr><td>{c}</td><td>{x}</td><td>{y}</td></tr>' for c,x,y in zip(('닮음','소품이 돋보이는 정도','재질 느낌'),a,b))}<tr><th>합계</th><th>{sum(a)}</th><th>{sum(b)}</th></tr></tbody></table></div>{talk([(f'x{j+1}','e13',t) for j,t in enumerate(C['say'])]+[('doctor','e10',f'{sum(a)} 대 {sum(b)}입니다. '+C['end'])])}<p class="hint">점수는 이야기 속 예시입니다.</p></div></section>
{'<section><div class="wrap"><h2>안경과 넥타이를 돌려 보기</h2><p>박사의 입체 인형을 직접 돌리면서, 안경과 넥타이가 어디까지 보이는지 확인해 보세요. 둥근 안경으로도 바꿀 수 있습니다.</p><div class="next"><a href="07_outfit_camera.html?who=doctor#stage">착장 촬영대에서 박사 열기 →</a></div></div></section>' if w=='doc' else ''}<section><div class="wrap"><h2>다음으로</h2><div class="next"><a href="{pv[0]}">← {pv[1]}</a><a href="{nx[0]}">{nx[1]} →</a></div></div></section>
'''
    nodes=[(f'application/{pr[0]}','Application',pr[1],pr[0].replace('_',' '),f'#{pr[0]}',pr[3]) for pr in ps]+[(f'concept/num-{w}','Concept',N[0],f'principle {w}','#num',N[3]),('method/one-change','Method','한 번에 하나만 바꾸기','Change one thing at a time',f'#{ps[0][0]}','기준 그림에서 카메라, 배치, 빛 가운데 하나만 바꿔 비교한다')]
    s+=kg(W['file'],nodes,[(f'concept/num-{w}','usedIn',f'application/{pr[0]}') for pr in ps]+[('method/one-change','usedIn',f'application/{pr[0]}') for pr in ps])+foot()+'</body></html>'
    open(f"{ROOT}/{W['file']}",'w').write(s)
def index():
    s=head(SER+' — 작은 물건을 주인공으로','하루·시아·모아·박사·작화선생의 소품 20개를 카메라 구도, 강조 구도, 빛의 명암으로 하나씩 바꿔 보는 연구실','index.html',[('#list','소품 20개'),('#how','보는 법'),('06_studio.html','소품 촬영대'),('07_outfit_camera.html','착장 촬영대')])
    if os.path.exists(ROOT+'/assets/img/cover.webp'): s+='<div class="cover"><div class="frame"><img class="art" src="assets/img/cover.webp" alt="소품 촬영대 앞에 모인 연구실 식구들" width="1600" height="900"></div></div>'
    s+=f'''<header class="hero"><div class="wrap"><span class="kicker">드로잉 연구실 · 소품 특집</span><h1>작은 물건을 주인공으로</h1><p class="lead">안경, 넥타이, 리본, 귀걸이, 운동화. 늘 곁에 있지만 그림에서는 묻히기 쉬운 소품 20개를 카메라, 배치, 빛으로 살려 봅니다.</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AU}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap"><div class="three"><h2>처음 오신 분께 — 세 줄로 먼저 보기</h2><ul><li><b>무엇을</b>: 다섯 사람의 소품을 네 장씩, 모두 80장으로 봅니다.</li><li><b>왜 중요한가</b>: 소품은 작아서 구도와 빛이 조금만 달라져도 차이가 크게 보입니다. 원리를 익히기에 좋습니다.</li><li><b>작업에서는</b>: 장면마다 붙은 프롬프트를 복사해 직접 만들고, 확인할 것 세 가지로 점검합니다.</li></ul></div>
{talk([('doctor','e07','오늘은 얼굴이 아니라 제 안경이 주인공입니다.'),('jupanbot','e16','안경을 크게 그리면 끝나는 일 아닙니까?'),('fruitfly','e07','크게만 그리면 반사 때문에 눈이 가려질걸. 카메라, 배치, 빛을 하나씩 바꿔 보자.'),('teacher','e01','제 연필도 잊지 마세요.')])}</div></section>
<section id="how"><div class="wrap"><h2>보는 법 — 한 번에 하나만 바꾸기</h2><div class="tbl"><table><thead><tr><th>그림</th><th>바꾸는 것</th><th>그대로 두는 것</th></tr></thead><tbody><tr><td>기준</td><td>없음</td><td>눈높이, 고른 빛, 흰 배경</td></tr><tr><td>카메라 구도</td><td>카메라의 방향과 높이</td><td>소품, 옷, 빛</td></tr><tr><td>강조 구도</td><td>화면 속 크기, 자리, 초점</td><td>소품, 옷, 빛</td></tr><tr><td>빛의 명암</td><td>빛의 방향과 세기</td><td>소품, 옷, 카메라, 배치</td></tr></tbody></table></div>{LG}<p class="muted">그림 아래 '가이드 선 보기'를 누르면 카메라, 배치, 빛의 방향을 약도로 볼 수 있습니다.</p></div></section>
<section id="fail"><div class="wrap"><h2>실제로 막혔던 곳 — 소품을 시켰는데 전신이 나왔다</h2><div class="fa"><figure><img src="assets/img/fail_haru_hem_light.webp" alt="빛만 바꾸라고 했는데 하루의 전신이 나온 그림" width="600" height="900" loading="lazy"><figcaption>처음: 밑단의 빛만 바꾸라고 했더니 하루 전신</figcaption></figure><figure><img src="assets/img/haru_hem_light.webp" alt="고친 뒤 밑단만 크게 나온 그림" width="1200" height="800" loading="lazy"><figcaption>고친 뒤: 밑단만 크게</figcaption></figure><figure><img src="assets/img/fail_moa_loafer_cam.webp" alt="로퍼를 위에서 보라고 했는데 모아의 전신이 나온 그림" width="600" height="900" loading="lazy"><figcaption>처음: 로퍼를 위에서 보라고 했더니 모아 전신</figcaption></figure><figure><img src="assets/img/moa_loafer_cam.webp" alt="고친 뒤 로퍼만 위에서 본 그림" width="1200" height="800" loading="lazy"><figcaption>고친 뒤: 로퍼만 위에서</figcaption></figure></div><p>처음에는 기준 그림과 함께 <b>전신 참고 그림</b>을 한 장 더 붙였습니다. 그러자 AI가 글보다 전신 그림의 구도를 따라간 그림이 많았습니다. 참고 그림과 문장을 고쳐 다시 만든 37장은 모두 소품이 크게 나왔습니다.</p><div class="box"><b>이렇게 고쳤습니다</b><ul><li>참고 그림은 기준 그림 한 장만 붙인다.</li><li>"전신을 보이지 말고, 소품이 화면에서 가장 크게"라고 적는다.</li><li>카메라를 바꿀 때는 "물건이 아니라 카메라를 옮긴다"고 적는다.</li></ul><p>세 가지를 한꺼번에 고쳤으므로, 어느 것이 가장 크게 작용했는지는 따로 확인하지 않았습니다.</p></div></div></section>
<section id="list"><div class="wrap"><h2>소품 20개</h2>'''
    for w in ORD:
        W=WHO[w]; s+=f'<h3 style="margin-top:26px">{face(*FACE[w])} <a href="{W["file"]}">{W["no"]}장 {E(CH[w]["title"])}</a></h3><div class="mini">'+''.join(f'<a href="{W["file"]}#{p[0]}"><img src="'+(f'assets/img/{p[0]}_base.webp' if os.path.exists(f"{ROOT}/assets/img/{p[0]}_base.webp") else f'assets/guide/{p[0]}_base.svg')+f'" alt="" width="600" height="400" loading="lazy"><span>{E(p[1])}</span></a>' for p in P[w])+'</div>'
    s+=f'''</div></section><section><div class="wrap"><figure class="art" style="margin:0"><img src="assets/img/group.webp" alt="자기 소품을 들어 보이는 하루, 시아, 박사, 작화선생, 모아" width="1200" height="800" loading="lazy"><figcaption>오늘의 모델 다섯 사람</figcaption></figure></div></section><section><div class="wrap"><h2>6장 소품 촬영대</h2><p>카메라, 크기와 자리, 빛을 직접 움직이며 박사의 안경을 찍어 봅니다.</p><div class="next"><a href="06_studio.html">촬영대로 가기 →</a></div></div></section><section id="outfit"><div class="wrap"><h2>7장 착장 촬영대</h2><p>소품을 넘어 옷 한 벌을 통째로 찍습니다. 입체 인형의 둘레로 카메라를 옮기면 보이는 옷과 숨는 옷이 바뀌고, 그 화면이 바로 구조화된 프롬프트로 적힙니다.</p><div class="mini" style="max-width:760px">'''+''.join(f'<a href="07_outfit_camera.html"><img src="assets/img/outfit_{k}.webp" alt="" width="800" height="1200" loading="lazy"><span>{t}</span></a>' for k,t in [("moa_front","정면"),("moa_q45","비스듬히"),("moa_side","왼쪽 옆"),("moa_back","뒤")])+f'''</div><div class="next"><a href="07_outfit_camera.html">착장 촬영대로 가기 →</a></div></div></section>
<section><div class="wrap"><h2>함께 보면 좋은 편</h2><ul><li><a href="{S1}02_light.html">구조 먼저 2부 · 빛과 그림자</a>: 밝기와 그림자의 기초</li><li><a href="{S1}appendix_curvature_folds.html">특별편 · 천의 기하학</a>: 옷에 주름이 생기는 까닭</li><li><a href="{L15}">드로잉 연구실 15 · 카메라 앵글 편</a>: 사람을 찍는 카메라</li></ul></div></section>
'''
    s+=kg('index.html',[('method/one-change','Method','한 번에 하나만 바꾸기','Change one thing at a time','#how','기준에서 카메라, 배치, 빛 가운데 하나만 바꿔 비교한다'),('method/camera','Method','카메라 구도','Camera angle','#how','카메라의 방향과 높이만 옮긴다'),('method/emphasis','Method','강조 구도','Emphasis by framing and focus','#how','크기, 자리, 초점으로 눈길을 소품에 모은다'),('method/light','Method','빛의 명암','Light and shade','#how','빛의 방향으로 재질과 부피를 보인다')],[('method/one-change','explains','method/camera'),('method/one-change','explains','method/emphasis'),('method/one-change','explains','method/light')])+foot()+'</body></html>'
    open(ROOT+'/index.html','w').write(s)
def studio():
    s=head('6장 소품 촬영대 — '+SER,'카메라, 배치, 빛을 움직이며 박사의 안경을 찍는 실험','06_studio.html',[('#stage','촬영대'),('#mis','미션'),('#note','읽는 법')])
    s+=f'''<header class="hero"><div class="wrap"><span class="kicker">6장 · 실험</span><h1>소품 촬영대 — 박사의 안경을 찍어 보자</h1><p class="lead">1~5장에서 배운 세 가지를 한 화면에서 움직입니다. 안경은 각도, 크기, 반사가 모두 눈에 보이는 소품입니다.</p></div></header>
<section id="stage"><div class="wrap"><h2>촬영대</h2><div class="stu"><div><svg id="sv" viewBox="0 0 600 400" role="img" aria-label="안경 촬영 화면"></svg><div class="readout" id="ro" aria-live="polite" style="margin-top:10px"></div></div><div>
<div class="seg" id="kind"><button type="button" data-v="round" aria-pressed="true">둥근 안경</button><button type="button" data-v="rect" aria-pressed="false">청록 사각 안경</button></div>
<label>카메라 옆 회전 <span id="v-yaw"></span><input type="range" id="yaw" min="-75" max="75" step="5" value="0"></label><label>카메라 높이 <span id="v-pit"></span><input type="range" id="pit" min="-45" max="45" step="5" value="0"></label><label>화면 속 크기 <span id="v-siz"></span><input type="range" id="siz" min="20" max="90" step="2" value="50"></label><label>가로 자리 <span id="v-px"></span><input type="range" id="px" min="20" max="80" step="1" value="50"></label><label>빛의 옆 방향 <span id="v-lit"></span><input type="range" id="lit" min="-80" max="80" step="5" value="0"></label></div></div></div></section>
<section id="mis"><div class="wrap"><h2>미션</h2><ol class="mis" id="ml"><li>둥근 렌즈의 폭을 정확히 절반으로 만들기 <span>— 아직</span></li><li>안경을 정면에서 찍으면서 반사로 눈이 가려지지 않게 하기 <span>— 아직</span></li><li>안경을 화면 너비의 40% 이하로 두고, 셋으로 나눈 세로선에 맞추기 <span>— 아직</span></li></ol><p class="hint">직접 움직여야 통과합니다.</p></div></section>
<section id="note"><div class="wrap"><h2>읽는 법</h2><div class="box"><ul><li><b>렌즈 폭</b>: 옆으로 60° 돌리면 cos 60° = 0.5라서 절반이 됩니다.</li><li><b>렌즈 반사</b>: 빛이 들어온 각과 나간 각은 같습니다. 카메라가 오른쪽 20°에 있으면, 왼쪽 20°에서 온 빛이 렌즈에 비쳐 카메라로 들어옵니다.</li><li><b>테의 그림자</b>: 테와 얼굴 사이가 2 cm일 때, 빛이 옆으로 45° 기울면 그림자는 2 × tan 45° = 2 cm 옆으로 밀립니다.</li></ul></div><div class="limit"><b>주의할 점</b> — 렌즈를 평평한 유리로, 빛을 한 방향으로 단순하게 놓은 실험입니다. 실제 렌즈는 볼록해서 반사가 더 넓은 각도에서 보입니다.</div>{talk([('jupanbot','e20','정면에서 정면 빛을 비추니 렌즈가 새하얘졌습니다.'),('fruitfly','e08','빛을 옆으로 조금만 옮겨 봐. 반사가 다른 데로 가거든.'),('doctor','e16','제 눈이 돌아왔군요. 이제 촬영을 마칩시다.')])}<div class="next"><a href="05_teacher.html">← 5장 작화선생의 소품</a><a href="07_outfit_camera.html">7장 착장 촬영대 →</a></div></div></section>
'''
    s+=kg('06_studio.html',[('concept/lens-ellipse','Concept','돌리면 좁아지는 렌즈','Foreshortened lens','#note','보이는 폭 = 실제 폭 × cos(각도)'),('concept/reflection','Concept','렌즈 반사','Law of reflection','#note','들어온 각과 나간 각이 같을 때 반사가 보인다'),('concept/frame-shadow','Concept','테의 그림자','Cast shadow offset','#note','밀린 거리 = 사이 거리 × tan(빛 각도)')],[('concept/lens-ellipse','relatedTo','concept/reflection'),('concept/reflection','relatedTo','concept/frame-shadow')])+foot()+'<script src="assets/studio.js"></script></body></html>'
    open(ROOT+'/06_studio.html','w').write(s)
def jobs():
    J=[]
    for w in ORD:
        for pr in P[w]:
            k=pr[0]; R=['refs/'+r for r in WHO[w]['refs']]
            for (v,h,_),q,t in zip(V,prompts(w,pr),changed(pr)):
                refs=(['out:doc_teal_base',R[0]] if k=='doc_round' else R) if v=='base' else [f'out:{k}_base']+([] if k=='doc_round' else [R[0]])
                J.append(dict(key=f'{k}_{v}',size='1536x1024',refs=refs,prompt=q,page=WHO[w]['file'],part=f"{WHO[w]['no']}장 {pr[1]} · {h}",alt=f"{WHO[w]['name']}의 {pr[1]} — {h}"))
    cast="Reference image 2 shows three women side by side: left Haru (pink hair with navy streaks, two round buns, lavender hoodie, white lab coat), middle Sia (long black hair, black dress, gray bow, white apron), right Moa (ash-beige wavy hair, white frilled headband, one white ribbon above her LEFT ear, camel cardigan, plaid bow tie). Reference image 3 shows two adults side by side: left the Doctor (dark spiky hair with a white streak, thick eyebrows, teal rectangular glasses, white lab coat, black vest, black tie), right the drawing teacher (dark navy bob hair, a yellow pencil behind her LEFT ear, gray work shirt, spiral sketchbook). Reference images that show several characters side by side are only identity sheets; do not copy their side-by-side layout."
    tl="All five people are adults: the women are in their twenties, the man is an adult man, all about 7 heads tall.\nNo text, letters, numbers or logos in the image."
    J.append(dict(key='cover',size='1536x1024',refs=['refs/style_cover.png','refs/trio.png','refs/duo.png'],page='index.html',part='표지(픽셀아트)',alt='소품 촬영대 앞에 모인 연구실 식구들',prompt=f"Website top cover illustration, wide 16:9.\nStyle: 16-bit RPG pixel art in the same look as reference image 1 (crisp small pixels, bold dark outlines, bright daylight). Use reference image 1 for the art style only, not for its scene.\n{cast}\nScene: a bright white laboratory turned into a small product photo studio. In the center, a round white display table under a soft lamp holds a pair of round glasses, a black tie, a gray bow, one lavender sneaker and a yellow pencil, drawn large and easy to read. The Doctor looks at the table through a camera on a tripod, the drawing teacher sketches beside him, Haru holds a white reflector board, Sia holds a small lamp, and Moa arranges the gray bow. All faces and hands stay in the middle three quarters of the picture height.\nBackground: mostly white, uncluttered.\n{tl}"))
    J.append(dict(key='group',size='1536x1024',refs=['refs/trio.png','refs/duo.png'],page='index.html',part='단체 그림',alt='자기 소품을 들어 보이는 다섯 사람',prompt=f"Illustration, wide 3:2.\nStyle: clean anime illustration with crisp line art and two-tone cel shading, in the same art style as the reference images.\n{cast.replace('Reference image 2','Reference image 1').replace('Reference image 3','Reference image 2')}\nScene: the five people stand in one row, seen from the waist up, and each shows one accessory to the viewer: Haru lifts one white hoodie string, Sia touches her gray bow, the Doctor in the center adjusts his teal rectangular glasses with one finger, the drawing teacher points at the yellow pencil behind her left ear, and Moa touches the white ribbon above her left ear. Each hand has five fingers.\nLight: soft daylight from the upper left. Background: plain white.\n{tl}"))
    open(ROOT+'/docs/image_requests/jobs.jsonl','w').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in J)); return len(J)
def redo_jobs():
    J=[]
    for w in ORD:
        for pr in P[w]:
            for (v,h,_),q in zip(V,prompts(w,pr)):
                k=pr[0]+'_'+v
                if k not in REDO: continue
                ref='refs/doc_teal_base.png' if k=='doc_round_base' else 'out:doc_round_base' if pr[0]=='doc_round' else f'refs/{pr[0]}_base.png'
                J.append(dict(key=k,size='1536x1024',refs=[ref],prompt=q,page=WHO[w]['file'],part=f"{WHO[w]['no']}장 {pr[1]} · {h}",alt=f"{WHO[w]['name']}의 {pr[1]} — {h}"))
    open(ROOT+'/docs/image_requests/jobs_redo.jsonl','w').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in J)); return len(J)
if __name__=='__main__':
    guides.make(); [chapter(w) for w in ORD]; index(); studio(); import outfit; outfit.page(); print('redo',redo_jobs())
