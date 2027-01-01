# -*- coding: utf-8 -*-
"""소품 가이드 선 그림(SVG) 80장: 기준·카메라·강조·빛. 글자는 넣지 않는다."""
import os, math
from data import P
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.join(ROOT,'assets','guide')
G,T,A,R,Y='#55616d','#0b8f8a','#b5179e','#d6302b','#d99a00'
def p(d,w=4,c=G,fill='#fff',dash=''): return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def l(d,w=3,c=G,dash=''): return p(d,w,c,'none',dash)
def c(x,y,r,w=4,f='#fff',k=G): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def bow(tail=70,s=1):
    return p(f'M-12 -8 Q-70 -70 -125 -48 Q-138 0 -125 48 Q-70 62 -12 10 Z')+p(f'M12 -8 Q70 -70 125 -48 Q138 0 125 48 Q70 62 12 10 Z')+p(f'M-12 14 L-48 {tail+30} L-14 {tail+40} L0 16 Z')+p(f'M12 14 L48 {tail+30} L14 {tail+40} L0 16 Z')+p('M-18 -16 h36 v34 h-36 Z')+l('M-28 -6 Q-70 -26 -98 -22 M28 -6 Q70 -26 98 -22 M-28 10 Q-66 22 -96 18 M28 10 Q66 22 96 18')
def rings(n,x0,x1,y): return ''.join(l(f'M{x0+(x1-x0)*i/(n-1)} {y-12} q-10 12 0 24',4) for i in range(n))
I={
'haru_cord':l('M-120 -95 Q0 40 120 -95',5)+l('M-95 -110 Q0 5 95 -110')+l('M-42 -40 Q-52 40 -46 85 M42 -40 Q52 30 44 70',7)+c(-46,94,10)+c(44,79,10)+l('M-46 104 v18 M44 89 v18',5),
'haru_pocket':p('M-85 -75 L85 -75 L85 55 Q85 90 50 90 L-50 90 Q-85 90 -85 55 Z')+l('M-76 -52 L76 -52')+l('M-74 -52 L-74 52 Q-74 80 -48 80 L48 80 Q74 80 74 52 L74 -52',2,G,'6 6')+l('M-85 -75 Q0 -95 85 -75'),
'haru_hem':p('M-62 -120 L-56 10 L56 10 L62 -120')+p('M-72 5 A72 18 0 0 0 72 5 L70 60 A70 18 0 0 1 -70 60 Z')+l('M-71 32 A71 18 0 0 0 71 32')+l('M34 -118 L30 20',2,G,'6 6')+l('M-50 78 Q-60 110 -80 125 M50 78 Q62 105 90 125'),
'haru_sneaker':p('M-120 -55 Q-90 -72 -55 -62 L0 -22 Q40 5 95 12 Q128 20 128 48 L-128 48 Q-136 0 -120 -55 Z')+p('M-130 48 H130 Q134 76 118 78 H-118 Q-134 76 -130 48 Z')+l('M62 7 Q58 30 70 48')+l('M-30 -42 L-44 -14 M-12 -28 L-26 0 M8 -16 L-6 12 M26 -6 L12 22',5)+l('M-120 -10 Q-96 -14 -86 48'),
'sia_bow':bow(70),'sia_backbow':bow(95),
'sia_cuff':p('M-60 -125 L-54 -30 L54 -30 L60 -125')+p('M-70 -35 A70 17 0 0 0 70 -35 L66 62 A66 17 0 0 1 -66 62 Z')+f'<circle cx="26" cy="6" r="10" fill="{G}"/><circle cx="26" cy="42" r="10" fill="{G}"/>'+l('M-44 78 Q-50 110 -40 128 M44 78 Q52 108 40 128'),
'sia_earring':l('M-60 -125 Q30 -130 34 -60 Q34 -15 0 -8 Q-28 -4 -34 -30',5)+l('M-30 -100 Q6 -98 4 -58')+l('M0 -14 Q14 10 0 24',4)+p('M0 22 Q34 70 30 92 Q24 122 0 122 Q-24 122 -30 92 Q-34 70 0 22 Z'),
'moa_headband':l('M-125 60 Q-100 -95 0 -95 Q100 -95 125 60',5)+l('M-100 68 Q-82 -66 0 -66 Q82 -66 100 68')+''.join(c(112*math.cos(t),-5-90*math.sin(t) if False else 52-147*math.sin(t),12,3) for t in [math.radians(a) for a in range(25,160,13)])+f'<g transform="translate(112 62) scale(.36)">{bow(80)}</g>',
'moa_bow':bow(55)+l('M-108 -50 L-104 50 M-76 -54 L-74 52 M-46 -38 L-44 34 M108 -50 L104 50 M76 -54 L74 52 M46 -38 L44 34 M-130 -18 L-18 -4 M130 -18 L18 -4 M-130 22 L-18 6 M130 22 L18 6',2),
'moa_button':l('M-52 -125 V125 M52 -125 V125',4)+''.join(l(f'M{x} -125 V125',1.5) for x in range(-40,48,11))+''.join(c(0,y,33)+c(0,y,24,2)+''.join(c(a,y+b,4,2.5) for a in(-7,7) for b in(-7,7)) for y in(-58,58)),
'moa_loafer':p('M-122 -40 Q-90 -52 -58 -40 Q-20 -8 40 -8 Q120 4 128 46 L-128 46 Q-132 0 -122 -40 Z')+p('M-130 46 H130 Q130 60 118 60 H-62 V80 H-126 Z')+l('M-44 -28 Q-34 10 -20 46 M-2 -10 Q10 14 14 46')+l('M28 -6 Q70 2 112 30',3,G,'6 6'),
'doc_teal':p('M-128 -38 H-26 Q-16 -38 -18 -24 L-28 26 Q-31 38 -44 38 H-112 Q-126 38 -128 24 L-136 -24 Q-138 -38 -128 -38 Z',7)+p('M128 -38 H26 Q16 -38 18 -24 L28 26 Q31 38 44 38 H112 Q126 38 128 24 L136 -24 Q138 -38 128 -38 Z',7)+l('M-18 -18 Q0 -30 18 -18',7)+c(-76,0,13,3)+c(76,0,13,3),
'doc_round':c(-70,0,54,6)+c(70,0,54,6)+l('M-17 -10 Q0 -26 17 -10',6)+l('M-124 -8 L-140 -14 M124 -8 L140 -14',6)+c(-70,0,13,3)+c(70,0,13,3),
'doc_knot':p('M-40 -40 L40 -40 L24 28 L-24 28 Z',5)+p('M-24 28 L24 28 L46 128 L-46 128 Z')+p('M-44 -46 L-120 -96 L-132 20 L-70 66 Z')+p('M44 -46 L120 -96 L132 20 L70 66 Z')+l('M0 36 Q-6 56 2 76'),
'doc_vest':p('M-22 -120 L22 -120 L30 30 L0 62 L-30 30 Z')+l('M-20 -92 H20')+p('M-120 -125 L-62 -125 L0 62 L62 -125 L120 -125 L128 128 L-128 128 Z',5,G,'none')+c(0,84,6,3)+c(0,112,6,3)+l('M-128 -60 L-104 128 M128 -60 L104 128'),
'tea_pencil':l('M-70 30 Q-96 -40 -40 -56 Q14 -58 10 0 Q6 44 -24 74 Q-44 92 -56 70',5)+l('M-52 -20 Q-20 -40 -12 -2')+p('M-44 46 L84 -82 L100 -66 L-28 62 Z',5)+p('M84 -82 L120 -102 L100 -66 Z')+l('M-36 54 L92 -74',2)+f'<path d="M108 -95 L120 -102 L113 -88 Z" fill="{G}"/>',
'tea_sleeve':p('M-72 -125 L-66 -40 L66 -40 L72 -125')+''.join(p(f'M{-82+i*4} {-44+i*30} A{82-i*4} 20 0 0 0 {82-i*4} {-44+i*30} L{80-i*4} {-12+i*30} A{80-i*4} 20 0 0 1 {-80+i*4} {-12+i*30} Z') for i in(2,1,0))+l('M-50 68 L-38 128 M50 68 L38 128'),
'tea_sketch':p('M-80 -110 H95 V110 H-80 Z',5)+''.join(l(f'M-62 {y} q-34 -12 -34 4 q0 12 24 6',4) for y in range(-94,110,20))+l('M95 20 Q50 14 46 30 Q50 42 95 40 M95 44 Q46 40 44 54 Q48 66 95 62 M95 68 Q52 66 52 78 Q56 88 95 84'),
'tea_collar':p('M-20 30 L-60 -100 L-118 -66 L-88 34 L-46 72 Z')+p('M20 30 L60 -100 L118 -66 L88 34 L46 72 Z')+l('M-14 34 V128 M14 34 V128')+c(0,56,8,3)+c(0,104,8,3)+l('M-60 -100 Q0 -60 60 -100'),
}
def wrap(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" width="600" height="400"><rect width="600" height="400" fill="#fff"/>{b}</svg>'
def icon(k,x,y,sx=1,sy=1,sk=0,op=1): return f'<g transform="translate({x} {y}) skewY({sk}) scale({sx:.3f} {sy:.3f})" opacity="{op}">{I[k]}</g>'
def cam(x,y,a,col=A):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="-15" y="-11" width="26" height="22" rx="4" fill="{col}"/><path d="M11 -5 L23 -11 V11 L11 5 Z" fill="{col}"/></g>'
def inset(yaw,pit):
    b=''
    def one(cy,ang,side):
        cx=505; r=66; s=f'<rect x="418" y="{cy-84}" width="174" height="168" rx="14" fill="#f6f8fa" stroke="#d5dbe2" stroke-width="2"/>'
        if side: # 옆에서 본 높이: 소품은 오른쪽, 카메라는 왼쪽
            ox,oy=cx+38,cy; a=math.radians(180+ang); z=(180,180+ang)
            s+=f'<rect x="{ox-8}" y="{oy-20}" width="16" height="40" rx="5" fill="{G}"/>'; r=88
        else: # 위에서 본 방향: 소품은 위, 카메라는 아래
            ox,oy=cx,cy-34; a=math.radians(90-ang); s+=f'<ellipse cx="{ox}" cy="{oy}" rx="24" ry="9" fill="{G}"/>'; r=76
        base=math.pi if side else math.pi/2
        bx,by=ox+r*math.cos(base),oy+r*math.sin(base); x,y=ox+r*math.cos(a),oy+r*math.sin(a)
        s+=f'<path d="M{ox} {oy} L{bx} {by}" stroke="{T}" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M{ox} {oy} L{x} {y}" stroke="{A}" stroke-width="3"/>'
        if abs(ang)>2: s+=f'<path d="M{ox+50*math.cos(base):.1f} {oy+50*math.sin(base):.1f} A50 50 0 0 {1 if a>base else 0} {ox+50*math.cos(a):.1f} {oy+50*math.sin(a):.1f}" fill="none" stroke="{T}" stroke-width="3"/>'
        return s+cam(x,y,math.degrees(math.atan2(oy-y,ox-x)))
    return one(105,yaw,False)+one(290,pit,True)
F={'haru_cord':(44,79),'haru_hem':(0,32),'haru_sneaker':(0,20),'sia_cuff':(26,24),'sia_earring':(0,75),'moa_headband':(112,62),'moa_button':(0,-58),'doc_round':(-70,0),'doc_vest':(0,62),'tea_pencil':(60,-50),'tea_sketch':(66,54),'tea_collar':(0,56)}
def make():
    os.makedirs(O,exist_ok=True)
    for ps in P.values():
        for pr in ps:
            k=pr[0]; cm,em,li=pr[6],pr[7],pr[8]
            ax=l('M300 20 V380 M60 200 H540',2,T,'8 8'); bb=f'<rect x="140" y="52" width="320" height="296" rx="6" fill="none" stroke="{T}" stroke-width="2.5"/>'
            open(f'{O}/{k}_base.svg','w').write(wrap(icon(k,300,200,1.08,1.08)+ax+bb))
            yaw,pit=cm[2],cm[3]; sx,sy=math.cos(math.radians(yaw)),math.cos(math.radians(pit))
            sk=-9*math.sin(math.radians(yaw)); w=150*1.25*sx; h=140*1.25*sy
            box=f'<path d="M{210-w} {200-h-sk*2} L{210+w} {200-h+sk*2} L{210+w} {200+h-sk*1.2} L{210-w} {200+h+sk*1.2} Z" fill="none" stroke="{T}" stroke-width="2.5"/>'
            open(f'{O}/{k}_cam.svg','w').write(wrap(icon(k,210,200,1.2*sx,1.2*sy,sk)+box+inset(yaw,pit)))
            s,x,y=em[2],em[3]*600,em[4]*400; fx,fy=F.get(k,(0,0))
            rot=' transform="rotate(-15 300 200)"' if k=='moa_bow' else ''
            th=l('M200 0 V400 M400 0 V400 M0 133.3 H600 M0 266.7 H600',2.5,T)
            pts=[(30,40),(570,40),(30,360),(570,360)]
            ar=''.join(l(f'M{a+(x-a)*.06:.0f} {b+(y-b)*.06:.0f} L{a+(x-a)*.42:.0f} {b+(y-b)*.42:.0f}',3,A,'2 9') for a,b in pts)
            open(f'{O}/{k}_emph.svg','w').write(wrap(f'<g{rot}>{icon(k,x-fx*s*.95,y-fy*s*.95,s*.95,s*.95)}</g>'+th+ar+f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{R}" stroke="#fff" stroke-width="3"/><rect x="3" y="3" width="594" height="394" fill="none" stroke="{T}" stroke-width="5"/>'))
            a=math.radians(li[2]); dx,dy=math.cos(a),-math.sin(a)
            gid='g'; x1,y1,x2,y2=50+50*dx,50+50*dy,50-50*dx,50-50*dy
            df=f'<defs><linearGradient id="g" x1="{x1:.0f}%" y1="{y1:.0f}%" x2="{x2:.0f}%" y2="{y2:.0f}%"><stop offset="0" stop-color="#ffd54a" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#1b2733" stop-opacity=".08"/><stop offset="1" stop-color="#1b2733" stop-opacity=".5"/></linearGradient><marker id="m" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{Y}"/></marker></defs>'
            def sun(dx,dy):
                lx,ly=300+235*dx,200+165*dy; n=(-dy,dx)
                return f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="17" fill="#ffd54a" stroke="{Y}" stroke-width="4"/>'+''.join(f'<path d="M{lx-26*dx+q*n[0]:.0f} {ly-26*dy+q*n[1]:.0f} L{lx-78*dx+q*n[0]:.0f} {ly-78*dy+q*n[1]:.0f}" stroke="{Y}" stroke-width="5" marker-end="url(#m)"/>' for q in(-22,0,22))
            b=df+icon(k,300-16*dx,200-16*dy,.86,.86,0,.22)+icon(k,300,200,.86,.86)
            if k=='doc_vest': b+=l('M276 97 L272 226 M324 97 L328 226',6,Y)+sun(-1,0)+sun(1,0)
            else: b+=f'<ellipse cx="300" cy="200" rx="135" ry="122" fill="url(#g)"/>'+sun(dx,dy)
            open(f'{O}/{k}_light.svg','w').write(wrap(b))
if __name__=='__main__': make(); print(len(os.listdir(O)))
