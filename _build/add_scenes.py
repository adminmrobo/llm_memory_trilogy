# -*- coding: utf-8 -*-
"""표지·연구실 장면을 완성된 페이지에 넣는다. 여러 번 돌려도 결과가 같다.
  python3 _build/add_scenes.py      (gen.py·build_index.py·kg/reapply.py 다음에 실행)
표지·움직이는 그림·대화·복습 그림을 7개 언어판에 모두 넣는다. 외국어 문장은 _build/i18n/<언어>.json(한국어→번역)에서 고친다.
그림 안 글자는 assets/lab/scenes.<언어>.js 로 함께 만들어진다."""
import os,re,glob,html,sys,json
B=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(B); sys.path.insert(0,B)
from scenes_data import *
V='20270101d'
LANGS=('en','zh','ja','uz','ru','vi'); I18N={l:json.load(open(os.path.join(B,'i18n',l+'.json'),encoding='utf-8')) for l in LANGS}; LG=None
def _(s): return I18N[LG][s] if LG and re.search('[가-힣]',s) else s
def js_table(l,src):
    """scenes.js 에 나오는 문장만 골라 언어별 표를 만든다."""
    d={k:v for k,v in I18N[l].items() if k in src or '{' in k or len(k)<22}
    return 'window.LAB_T='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n'
def block(scene,data,cast,hid=None):
    t,sub,lines=data; t,sub=_(t),_(sub); o='<div class="ls" data-nogloss%s><h3>%s</h3><p class="ls-sub">%s</p>'%(' id="%s"'%hid if hid else '',t,sub)
    o+='<canvas data-scene="%s" data-cast="%s" role="img" aria-label="%s. %s. %s"></canvas><p class="ls-cap"></p><div class="ls-bar"><button type="button" aria-pressed="true">%s</button><input type="range" min="0" max="10" value="0" aria-label="%s"></div>'%(scene,cast,_('움직이는 그림'),html.escape(t),html.escape(sub),_('멈추기'),_('그림 시간 옮기기'))
    if scene in NOTE: o+='<p class="ls-note">%s</p>'%_(NOTE[scene])
    o+='<div class="ls-talk">'; prev=None; side=False
    for k,s in lines:
        w=k.split('_')[0]
        o+='<div class="ls-line ls-%s%s"><img src="%s%s.webp" width="72" height="72" loading="lazy" alt=""><div><b>%s</b><p>%s</p></div></div>'%(w,' r' if w[0]=='x' else '',cast,k,_(NAME[w]),_(s))
    return o+'</div></div>'
NOTE={'1_3':'물결 모양은 이해를 돕는 그림이고, 적힌 숫자는 본문의 이론값이에요.','2_4':'한 번에 80%가 남는다는 것은 설명을 위한 가정이에요.','3_3':'본문의 설명용 모형에서 계산한 값이에요.','3_5':'그림은 방 36개 미로에서 돌린 한 판의 예이고, 비율은 본문의 200판 실험값이에요.','swarm':'원문의 세 구조를 단순하게 그린 그림이에요. 일꾼 수는 실제와 달라요.'}
MARK=lambda k,s:'<!-- lab-scene:%s -->%s<!-- /lab-scene:%s -->'%(k,s,k)
FIG=lambda k:'<figure class="lab-art"><picture><source media="(max-width:800px)" srcset="assets/img/art_%s_800.webp"><img src="assets/img/art_%s.webp" width="1200" height="675" loading="lazy" alt="%s"></picture><figcaption>%s</figcaption></figure>'%(k,k,html.escape(_(ART[k][0])),_(ART[k][1]))
def strip(t): return re.sub(r'<!-- lab-scene:(\w+) -->.*?<!-- /lab-scene:\1 -->','',t,flags=re.S)
HEAD='<link rel="stylesheet" href="assets/lab/scenes.css?v=%s">'%V; TAIL=lambda:('<script src="assets/lab/scenes.%s.js?v=%s"></script>'%(LG,V) if LG else '')+'<script src="assets/lab/scenes.js?v=%s"></script>'%V
def main():
    global LG
    src=open(os.path.join(ROOT,'assets/lab/scenes.js'),encoding='utf-8').read(); n=0
    for l in LANGS: open(os.path.join(ROOT,'assets/lab/scenes.%s.js'%l),'w',encoding='utf-8').write(js_table(l,src))
    ko22=strip(open(glob.glob(os.path.join(ROOT,'2_2_*.html'))[0].split('.html')[0].split('.')[0]+'.html',encoding='utf-8').read()); nb=ko22[:ko22.index('<div class="bridge field"><h4>창을 키우는 길 말고')].count('<div class="bridge field">')
    for p in sorted(glob.glob(os.path.join(ROOT,'*.html'))):
        f=os.path.basename(p); m=re.match(r'(index|(\d)_(\d)_\w+?)(?:\.(en|zh|ja|uz|ru|vi))?\.html$',f)
        if not m: continue
        LG=m[4]; key='index' if m[1]=='index' else m[2]+'_'+m[3]; t=strip(open(p,encoding='utf-8').read()); alt=html.escape(html.unescape(re.sub(r'<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S)[1])).strip())
        chip=re.search(r'<span class="cover-chip">.*?</span>',t)[0]
        cov='<!-- lab-cover --><header class="cover has-img" id="cover" data-img="cover_%s"><picture><source media="(max-width:800px)" srcset="assets/img/cover_%s_800.webp"><img class="real" src="assets/img/cover_%s.webp" width="1600" height="900" alt="%s" fetchpriority="high"></picture>%s</header><!-- /lab-cover -->'%(key,key,key,alt,chip)
        t,c=re.subn(r'<!-- lab-cover -->.*?<!-- /lab-cover -->',lambda _:cov,t,count=1,flags=re.S); assert c==1,f
        t=re.sub(r'assets/img/og_\w+\.jpg','assets/img/og_%s.jpg'%key,t)
        if key=='index':
            t=t.replace('display:block;image-rendering:pixelated}','display:block}')
            t=re.sub(r'(<a class="icard" href="(\d_\d)_[^"]*">)(?:<img[^>]*>)?',lambda q:q[1]+'<img class="ith" src="assets/img/cover_%s_800.webp" width="800" height="450" loading="lazy" alt="">'%q[2],t)
            if '.ith{' not in t: t=t.replace('</style>','.ith{width:100%;height:auto;border-radius:10px;display:block}</style>',1)
        else:
            C='assets/lab/cast/'; sec='<section class="level" id="scene"><div class="wrap">'+block(key,D[key],C)+'</div></section>'
            a=re.search(r'<section class="level" id="%s">'%('big' if 'id="big"' in t else 'lv1'),t); assert a,f
            t=t[:a.start()]+MARK('main',sec)+t[a.start():]
            if key=='3_5': i=t.index('<div class="quiz" data-quiz="lv2">'); t=t[:i]+MARK('swarm',block('swarm',SW35,C))+t[i:]
            if key=='2_2': i=[q.start() for q in re.finditer('<div class="bridge field">',t)][nb]; i=t.index('</div>',i)+6; t=t[:i]+MARK('split',block('split',SPLIT,C))+t[i:]
            i=t.index('<section class="level" id="sum">'); i=re.compile(r'<div class="lvhead">.*?</p></div>',re.S).search(t,i).end(); t=t[:i]+MARK('art',FIG(key))+t[i:]
            if 'href="#scene"' not in t: t=t.replace('<a href="#lv1">','<a href="#scene">'+_('움직이는 그림')+'</a><a href="#lv1">',1)
            if HEAD not in t: t=re.sub(r'<link rel="stylesheet" href="assets/lab/[^>]*>','',t).replace('</head>',HEAD+'</head>',1)
            if TAIL() not in t: t=re.sub(r'<script src="assets/lab/[^>]*></script>','',t); j=t.rindex('</body>'); t=t[:j]+TAIL()+t[j:]
        open(p,'w',encoding='utf-8').write(t); n+=1
    print('장면·표지 넣음',n)
if __name__=='__main__': main()
