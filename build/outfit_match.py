"""받은 그림과 인형의 윤곽 겹침을 잰다: 키와 가운데를 맞춘 뒤 겹친 넓이 ÷ 둘을 합친 넓이. python3 build/outfit_match.py <받은 그림 폴더> <인형 윤곽 폴더>"""
import sys,os,json,numpy as np
from PIL import Image
from scipy import ndimage as N
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def norm(m):
    l,n=N.label(m);m=N.binary_fill_holes(l==1+np.argmax(N.sum(m,l,range(1,n+1))));y=np.where(m.any(1))[0];x=np.where(m.any(0))[0]
    c=Image.fromarray(m[y[0]:y[-1]+1,x[0]:x[-1]+1]);w=round(c.width*600/c.height);o=np.zeros((600,700),bool);o[:,350-w//2:350-w//2+w]=np.array(c.resize((w,600)));return o
def sil(f):   # 바깥 흰 바탕과 옅은 그림자를 가장자리에서 채워 들어가고, 외곽선에서 멈춘다. 외곽선의 틈은 2점 넓혀 막았다가 되돌린다
    a=np.array(Image.open(f).convert('RGB')).astype(int);bg=(a.min(2)>168)&(a.max(2)-a.min(2)<30);ink=N.binary_dilation(~bg,iterations=2);l,_=N.label(~ink);e=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    return norm(N.binary_opening(N.binary_erosion(~np.isin(l,list(e)),iterations=2),iterations=2))
def mask(f):return norm(np.array(Image.open(f).convert('L'))>128)
def iou(a,b):return max((a&np.roll(b,s,1)).sum()/(a|np.roll(b,s,1)).sum() for s in range(-40,41,2))
if __name__=='__main__':
    p=R+'/build/outfit_match.json';D=json.load(open(p)) if os.path.exists(p) else {}
    for f in sorted(os.listdir(sys.argv[1])):
        k=f[7:-4]
        if f.startswith('outfit_'):
            A,B=sil(f'{sys.argv[1]}/{f}'),mask(f'{sys.argv[2]}/{k}.png');D[k]=round(100*iou(A,B))
            Image.open(f'{sys.argv[1]}/{f}').convert('RGB').resize((800,1200),Image.LANCZOS).save(f'{R}/assets/img/outfit_{k}.webp',quality=86,method=6)
            if len(sys.argv)>3:Image.fromarray(np.stack([A,B,B],-1).astype('uint8')*200).save(f'{sys.argv[3]}/{k}.png')
    json.dump(D,open(p,'w'),indent=1);print(D)
