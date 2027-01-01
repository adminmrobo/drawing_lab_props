"""언어팩이 만든 번역판을 저장소에 맞게 마무리한다: 편 링크, 실험 화면 글자표, 공용 스크립트.
python3 build/i18n/assemble.py <언어팩 작업 폴더>  (그 폴더에서 langpack.py merge 를 마친 뒤)"""
import sys,os,re,json,html,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); W=sys.argv[1]; L6=['en','zh','ja','ru','uz','vi']; bad=0
P=[os.path.basename(f) for f in glob.glob(R+'/*.html') if os.path.basename(f).count('.')==1]
ps=lambda f:[html.unescape(x) for x in re.findall(r'<p>(.*?)</p>',open(f).read(),flags=re.S)]
K=ps(W+'/zz_keys.html'); os.makedirs(R+'/assets/i18n',exist_ok=True)
for L in L6:
    V=ps(f'{W}/dist/zz_keys.{L}.html'); assert len(K)==len(V),(L,len(K),len(V))
    for k,v in zip(K,V):
        if sorted(re.findall(r'\{\w\}',k))!=sorted(re.findall(r'\{\w\}',v)) or re.search('[가-힣]',v): bad=1; print('글자표',L,k,'→',v)
    open(f'{R}/assets/i18n/{L}.js','w').write('window.L10N='+json.dumps(dict(zip(K,V)),ensure_ascii=False)+';\n')
    for p in P:
        s=open(f'{W}/dist/{p[:-5]}.{L}.html').read()
        for q in P: s=re.sub(r'href="'+re.escape(q)+r'(?=["#?])',f'href="{q[:-5]}.{L}.html',s)
        s=re.sub(r'(<script type="application/(?:ld\+)?json"[^>]*>)(.*?)(</script>)',lambda m:m[1]+re.sub(r'(["/])('+'|'.join(re.escape(q[:-5]) for q in P)+r')\.html(?=["#])',lambda k:f'{k[1]}{k[2]}.{L}.html',m[2])+m[3],s,flags=re.S)
        s=s.replace('src="assets/panels.js"',f'src="assets/panels.{L}.js"')
        for j in ('studio','outfit'): s=s.replace(f'<script src="assets/{j}.js">',f'<script src="assets/i18n/{L}.js"></script><script src="assets/{j}.js">')
        eng=f'https://adminmrobo.github.io/drawing_lab_engine_part01/'; s=s.replace(f'href="{eng}"',f'href="{eng}index.{L}.html"')
        open(f'{R}/{p[:-5]}.{L}.html','w').write(s)
# 한국어판에도 언어 고르기를 넣은 판을 쓴다
for p in P:
    f=f'{W}/dist/{p}'
    if os.path.exists(f): open(f'{R}/{p}','w').write(open(f).read())
print('글자표 오류' if bad else '조립 끝')
