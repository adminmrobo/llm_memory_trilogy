# -*- coding: utf-8 -*-
"""기억 3부작 표지 19장: 400x225 픽셀 그림을 4배로 키운다.
  python3 _build/make_covers.py <캐릭터 팩 webp/192 폴더> <나갈 폴더>
캐릭터: adminmrobo/fruitfly-lab-expressions 공식 표정 그림(캐릭터 팩 192px)"""
import sys,os,math,random
from PIL import Image,ImageDraw,ImageFilter
if '--force' not in sys.argv: sys.exit('지금 표지는 GPT 그림이다(_build/import_gpt.py). 예전 방식 표지로 되돌리려면 끝에 --force 를 붙인다.')
PACK,OUT=sys.argv[1],sys.argv[2]; W,H=400,225; os.makedirs(OUT,exist_ok=True)
AM=(255,196,92);MI=(94,227,176);BL=(120,180,255);PK=(255,134,184);VI=(176,124,255);PA=(240,222,182);RD=(240,96,84);DK=(22,20,34);WD=(112,70,44)
mix=lambda a,b,t:tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def spr(k,h,flip=False):
    im=Image.open((f'{PACK}/{k.split(chr(95))[0]}/{k}.webp')).convert('RGBA'); im=im.crop(im.getbbox()); w=max(1,round(im.width*h/im.height)); im=im.resize((w,h),Image.LANCZOS)
    a=im.getchannel('A').point(lambda v:255 if v>120 else 0); rgb=im.convert('RGB').quantize(40,dither=Image.Dither.NONE).convert('RGB'); rgb.putalpha(a)
    return rgb.transpose(Image.FLIP_LEFT_RIGHT) if flip else rgb
def glow(im,x,y,r,c,s=.5):
    px=im.load()
    for j in range(max(0,int(y-r)),min(H,int(y+r))):
        for i in range(max(0,int(x-r)),min(W,int(x+r))):
            d=math.hypot(i-x,j-y)/r
            if d<1:
                t=(1-d)**2*s; t=math.floor(t*9+((i+j)%2)*.5)/9
                if t>0: px[i,j]=mix(px[i,j],c,min(.9,t))
def room(tone,seed):
    R=random.Random(seed); im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(0,160,8):
        for x in range(-16,W,24):
            o=12 if (y//8)%2 else 0; c=mix(tone,DK,.55+R.random()*.1); d.rectangle((x+o,y,x+o+22,y+6),fill=c)
            d.line((x+o,y+7,x+o+23,y+7),fill=mix(tone,DK,.78))
    for y in range(160,H,10):
        c=mix((70,46,40),DK,.25+(y-160)/180); d.rectangle((0,y,W,y+9),fill=c); d.line((0,y,W,y),fill=mix(c,(0,0,0),.4))
        for x in range((y*7)%60,W,60): d.line((x,y,x,y+9),fill=mix(c,(0,0,0),.4))
    for sx in (4,W-62):                       # 양쪽 선반
        d.rectangle((sx,20,sx+58,158),fill=mix(WD,DK,.62))
        for s in range(4):
            y=52+s*34; d.rectangle((sx,y,sx+58,y+3),fill=mix(WD,(0,0,0),.1)); x=sx+4
            while x<sx+52:
                if R.random()<.3:
                    c=R.choice([MI,BL,PK,VI,AM]); d.rectangle((x+2,y-14,x+5,y-10),fill=mix(c,(255,255,255),.5)); d.ellipse((x-1,y-11,x+8,y-1),fill=mix(c,DK,.2)); d.point((x+1,y-8),fill=(255,255,255)); x+=12
                else:
                    h=R.randint(12,22); w=R.randint(3,6); c=mix(R.choice([RD,BL,AM,MI,VI,PA]),DK,.5); d.rectangle((x,y-h,x+w,y-1),fill=c); d.line((x+1,y-h+3,x+w-1,y-h+3),fill=mix(c,(255,255,255),.35)); x+=w+1
    for lx in (96,W-96):
        d.line((lx,0,lx,16),fill=(60,60,70)); d.polygon([(lx-9,24),(lx+9,24),(lx+4,15),(lx-4,15)],fill=(90,80,70)); d.rectangle((lx-3,24,lx+3,26),fill=(255,240,190)); glow(im,lx,28,54,AM,.5)
    return im,ImageDraw.Draw(im)
def paper(d,x,y,w,h,c=PA,lines=3):
    d.rectangle((x+1,y+1,x+w+1,y+h+1),fill=(20,16,20)); d.rectangle((x,y,x+w,y+h),fill=c)
    for i in range(lines):
        yy=y+3+i*max(3,(h-4)//max(1,lines)); 
        if yy<y+h-1: d.line((x+2,yy,x+w-2-(i%2)*3,yy),fill=mix(c,(90,70,50),.55))
def board(im,d,x0=82,y0=32,x1=318,y1=124,c=MI):
    d.rectangle((x0-4,y0-4,x1+4,y1+4),fill=mix(WD,(0,0,0),.15)); d.rectangle((x0-2,y0-2,x1+2,y1+2),fill=mix(WD,(255,255,255),.12)); d.rectangle((x0,y0,x1,y1),fill=(18,30,42)); 
    for gx in range(x0+10,x1,14): d.line((gx,y0,gx,y1),fill=(24,40,54))
    for gy in range(y0+10,y1,14): d.line((x0,gy,x1,gy),fill=(24,40,54))
def arrow(d,x0,y0,x1,y1,c,w=2):
    d.line((x0,y0,x1,y1),fill=c,width=w); a=math.atan2(y1-y0,x1-x0)
    for s in (2.6,-2.6): d.line((x1,y1,x1+7*math.cos(a+s),y1+7*math.sin(a+s)),fill=c,width=w)
# ---- 편마다 다른 가운데 소품 ----
def p11(im,d):
    board(im,d); R=random.Random(4)
    for i in range(28):
        h=int(20+14*math.sin(i*.9)+R.random()*18); x=88+i*8; on=16<=i<=22; c=AM if on else (52,66,84); 
        if i==7: h=64; c=mix(RD,DK,.45)
        d.rectangle((x,118-h,x+5,118),fill=c)
    d.rectangle((213,42,271,121),outline=MI,width=2); glow(im,242,82,44,AM,.3)
def p12(im,d):
    board(im,d)
    for i,(x,r) in enumerate([(110,38),(168,24),(216,15),(254,9),(284,5),(306,2)]):
        for k in range(r,0,-5): d.ellipse((x-k,78-k,x+k,78+k),outline=mix(AM,(18,30,42),i*.15+(1-k/r)*.1))
        d.ellipse((x-2,76,x+2,80),fill=AM)
def p13(im,d):
    board(im,d)
    for k,(y,c) in enumerate([(58,BL),(100,PK)]):
        for x in range(86,315):
            u=(x-86)/229; A=18*((1+u*50)**-.28) if k==0 else 18*math.exp(-u*7); yy=int(y+A*math.sin(x*.28)); d.rectangle((x,yy,x+1,yy+2),fill=c); 
    d.line((84,79,316,79),fill=(50,70,88))
def p14(im,d):
    board(im,d); R=random.Random(2)
    for i in range(9):
        c=mix((18,30,42),PA,.12+i*.09); paper(d,92+i*17,58+(i%2)*4,13,16,c,2)
    arrow(d,250,68,262,68,AM); d.rectangle((268,48,306,90),fill=AM); d.rectangle((271,51,303,87),fill=(255,232,170)); 
    for i in range(5): d.line((275,58+i*6,299-i*3,58+i*6),fill=(150,100,40))
    glow(im,287,68,38,AM,.3)
def p15(im,d):
    board(im,d); d.rectangle((140,42,260,116),fill=(232,226,206)); 
    for i in range(6): d.line((146,54+i*10,254 if i!=2 else 200,54+i*10),fill=(150,140,120))
    for i in range(12): d.ellipse((143+i*10,38,147+i*10,44),outline=(150,150,160))
    d.polygon([(206,82),(262,36),(272,46),(216,92)],fill=AM); d.polygon([(206,82),(216,92),(201,97)],fill=(90,60,40)); d.rectangle((120,78,150,94),fill=PK); d.rectangle((120,78,131,94),fill=(250,240,240))
    for i in range(9): d.rectangle((94+(i*13)%40,50+(i*17)%56,96+(i*13)%40,52+(i*17)%56),fill=(110,120,140))
def p16(im,d):
    for cx,hs,cs in [(146,(54,38,28),(AM,BL,PK)),(254,(28,54,46),(AM,BL,PK))]:
        for i,(h,c) in enumerate(zip(hs,cs)):
            x=cx-36+i*25; d.rectangle((x,118-h,x+22,118),fill=mix(c,DK,.3)); d.rectangle((x,118-h,x+22,121-h),fill=mix(c,(255,255,255),.3))
            if h==54: 
                d.rectangle((x+6,40,x+16,52),fill=AM); d.line((x+3,42,x+19,42),fill=AM); d.rectangle((x+9,52,x+13,58),fill=AM); glow(im,x+11,48,28,AM,.5)
def scroll(d,x0,x1,y,h,dim=None):
    d.rectangle((x0,y,x1,y+h),fill=PA)
    for i,x in enumerate(range(x0+6,x1-26,30)):
        c=[BL,MI][i%2]; c=mix(c,PA,.2); yy=y+5+(i%2)*(h//2-2); d.rectangle((x,yy,x+22,yy+h//2-8),fill=c); d.line((x+3,yy+3,x+17,yy+3),fill=(70,80,100)); d.line((x+3,yy+6,x+12,yy+6),fill=(70,80,100))
def p21(im,d):
    scroll(d,150,316,54,44); d.polygon([(150,54),(150,98),(120,124),(104,118),(118,74)],fill=mix(PA,DK,.55)); d.rectangle((196,40,310,112),outline=MI,width=3); glow(im,253,76,62,MI,.28)
def p22(im,d):
    board(im,d); d.rectangle((96,92,118,114),fill=BL); d.rectangle((210,38,290,118),fill=mix(BL,DK,.35)); 
    for i in range(8):
        for j in range(8):
            q=abs(j-3.5)<2; c=mix(BL,DK,.62) if q else mix(BL,(255,255,255),.1); d.rectangle((212+i*10,40+j*10,218+i*10,46+j*10),fill=c)
    arrow(d,132,98,196,80,AM)
def p23(im,d):
    for i,(c,y) in enumerate([(VI,40),(MI,40),(AM,40)]):
        x=88+i*80; d.rectangle((x,y,x+66,y+82),fill=mix(WD,DK,.2)); d.rectangle((x+3,y+3,x+63,y+79),fill=mix(c,DK,.55)); d.rectangle((x+6,y+34,x+60,y+60),fill=mix(c,DK,.25)); d.rectangle((x+28,y+48,x+38,y+51),fill=AM)
        if i==0:
            for a in range(6): d.ellipse((x+12+a*8,y+10+(a%2)*9,x+15+a*8,y+13+(a%2)*9),fill=c); 
        elif i==1: paper(d,x+14,y+8,38,22,PA,4)
        else:
            for k in range(4): paper(d,x+10+k*12,y+14-(k%2)*5,10,20,PA,2)
        glow(im,x+33,y+22,30,c,.3)
def p24(im,d):
    w,h,x=62,78,88
    for i in range(6):
        paper(d,int(x),int(118-h),int(w),int(h),mix(PA,DK,i*.05),max(1,int(9*.8**i))); x+=w+5; w*=.72; h*=.76
def p25(im,d):
    for i in range(5):
        for j in range(3):
            x=92+i*44; y=36+j*29; d.rectangle((x,y,x+40,y+25),fill=mix(WD,DK,.1)); d.rectangle((x+2,y+2,x+38,y+23),fill=mix(WD,DK,.35)); d.rectangle((x+16,y+14,x+24,y+16),fill=AM)
    d.rectangle((222,62,266,94),fill=DK); paper(d,230,44,28,38,PA,5); d.rectangle((220,80,268,96),fill=mix(WD,(255,255,255),.15)); d.rectangle((240,87,248,89),fill=AM); glow(im,244,62,44,MI,.55)
def p26(im,d):
    for i,(h,c) in enumerate([(74,BL),(26,PK),(24,MI),(6,AM)]):
        x=100+i*54; d.rectangle((x,116-h,x+38,116),fill=mix(c,DK,.25)); 
        for y in range(118-h,116,5): d.line((x,y,x+38,y),fill=mix(c,(255,255,255),.15))
        glow(im,x+19,116-h,20,c,.35)
    d.rectangle((88,117,312,121),fill=WD)
def p31(im,d):
    R=random.Random(8)
    for i,c in enumerate([BL,AM,MI]):
        x=100+i*72; d.polygon([(x,88),(x+56,88),(x+49,122),(x+7,122)],fill=mix(c,DK,.3)); d.rectangle((x-3,84,x+59,89),fill=mix(c,(255,255,255),.1))
        for k in range(3): paper(d,x+8+k*14,68+(k%2)*6,11,15,mix(PA,c,.25),2)
    for i in range(12): paper(d,R.randint(92,300),R.randint(30,54),8,6,mix(PA,DK,.45),1)
def p32(im,d):
    for cx,c in ((150,AM),(250,BL)):
        d.ellipse((cx-36,38,cx+36,110),fill=mix(WD,(255,255,255),.1)); d.ellipse((cx-32,42,cx+32,106),fill=(238,232,214)); 
        for a in range(12): d.rectangle((cx+27*math.cos(a*math.pi/6)-1,74+27*math.sin(a*math.pi/6)-1,cx+27*math.cos(a*math.pi/6)+1,74+27*math.sin(a*math.pi/6)+1),fill=(80,70,70))
        d.line((cx,74,cx+(16 if c==AM else 0),60 if c==AM else 52),fill=(60,50,60),width=3); d.line((cx,74,cx-12,84),fill=RD,width=2); glow(im,cx,74,46,c,.25)
    paper(d,186,88,28,30,PA,4)
def p33(im,d):
    R=random.Random(5)
    for i in range(18):
        x=92+(i%6)*37; y=36+(i//6)*29; old=i in(2,7,9,16); paper(d,x,y,29,22,mix(PA,DK,.55) if old else PA,3)
        if old: d.line((x+4,y+4,x+25,y+18),fill=RD,width=2)
        else: d.ellipse((x+21,y+14,x+27,y+20),fill=MI)
def p34(im,d):
    R=random.Random(3)
    for i in range(70): d.rectangle((90+R.randint(0,92),34+R.randint(0,84),0+92+R.randint(0,0)+0,0+0),fill=None) if 0 else paper(d,88+R.randint(0,88),32+R.randint(0,80),7,8,mix(PA,DK,R.random()*.5),1)
    for i in range(7): d.line((184,42+i*12,214,78),fill=mix(MI,DK,.35))
    for i in range(16):
        x=222+(i%4)*21; y=42+(i//4)*19; d.ellipse((x,y,x+13,y+13),fill=mix(MI,DK,.1)); d.rectangle((x+3,y+3,x+5,y+5),fill=(255,255,255)); glow(im,x+6,y+6,12,MI,.35)
def p35(im,d):
    board(im,d); R=random.Random(11); n,m=15,5; cs=14; seen={(0,2)}; st=[(0,2)]; X=lambda c:93+c*cs; Y=lambda r:42+r*cs; par={}
    while st:
        c,r=st[-1]; nb=[(c+a,r+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=c+a<n and 0<=r+b<m and (c+a,r+b) not in seen]
        if not nb: st.pop(); continue
        q=R.choice(nb); par[q]=(c,r); seen.add(q); st.append(q)
        d.line((X(c)+5,Y(r)+5,X(q[0])+5,Y(q[1])+5),fill=(58,82,104),width=8)
    q=(14,1); d.rectangle((X(14)+1,Y(1)+1,X(14)+9,Y(1)+9),fill=AM)
    while q in par: p=par[q]; d.line((X(q[0])+5,Y(q[1])+5,X(p[0])+5,Y(p[1])+5),fill=MI,width=2); q=p
    glow(im,X(14)+5,Y(1)+5,24,AM,.6)
def p36(im,d):
    for i,(c,w) in enumerate([(AM,150),(MI,172),(BL,194),(VI,216)]):
        y=36+i*21; x=200-w//2; d.rectangle((x,y,x+w,y+18),fill=mix(c,DK,.35)); d.rectangle((x,y,x+w,y+3),fill=mix(c,(255,255,255),.25)); 
        for k in range(x+10,x+w-12,22): paper(d,k,y+6,12,8,mix(PA,c,.3),1)
    glow(im,200,50,80,AM,.25)
def pidx(im,d):
    d.polygon([(122,70),(316,36),(316,122),(122,84)],fill=mix(AM,DK,.55)); d.rectangle((94,58,124,96),fill=mix(WD,(255,255,255),.1)); d.rectangle((98,62,120,92),fill=(255,236,170)); d.line((109,62,109,92),fill=WD); d.line((98,77,120,77),fill=WD)
    for i in range(3):
        for j in range(4): x=236+i*27; y=34+j*22; d.rectangle((x,y,x+25,y+20),fill=mix(WD,(255,255,255),.05)); d.rectangle((x+2,y+2,x+23,y+18),fill=mix(WD,DK,.2)); d.rectangle((x+10,y+10,x+15,y+12),fill=AM)
    glow(im,109,77,60,AM,.5); glow(im,250,78,60,AM,.2)
T1,T2,T3=(58,62,104),(44,84,92),(92,58,96)
S=[('index',pidx,(60,58,98),['fly_e08','sia_e08','doc_e07','asst_e01','moa_e01','robo_e12'],['x1_e01','x2_e09','x3_e04']),
('1_1',p11,T1,['sia_e07','doc_e09','moa_e09'],['x1_e04','x2_e13','x3_e01']),('1_2',p12,T1,['moa_e04','fly_e09','sia_e09'],['x3_e09','x1_e13','x2_e01']),('1_3',p13,T1,['sia_e08','robo_e12','moa_e12'],['x2_e04','x3_e01','x1_e09']),
('1_4',p14,T1,['moa_e07','asst_e09','sia_e01'],['x1_e01','x3_e13','x2_e09']),('1_5',p15,T1,['sia_e12','robo_e08','moa_e04'],['x2_e01','x1_e04','x3_e15']),('1_6',p16,T1,['moa_e12','fly_e12','sia_e16'],['x3_e16','x2_e04','x1_e01']),
('2_1',p21,T2,['sia_e04','asst_e07','moa_e08'],['x1_e15','x3_e04','x2_e09']),('2_2',p22,T2,['moa_e24','robo_e09','sia_e07'],['x2_e13','x1_e24','x3_e09']),('2_3',p23,T2,['sia_e08','doc_e07','moa_e01'],['x3_e01','x1_e09','x2_e16']),
('2_4',p24,T2,['moa_e02','fly_e09','sia_e09'],['x1_e02','x2_e09','x3_e04']),('2_5',p25,T2,['sia_e01','asst_e08','moa_e12'],['x2_e01','x3_e01','x1_e04']),('2_6',p26,T2,['moa_e07','robo_e01','sia_e10'],['x3_e13','x1_e01','x2_e16']),
('3_1',p31,T3,['sia_e07','doc_e08','moa_e09'],['x1_e09','x2_e13','x3_e15']),('3_2',p32,T3,['moa_e17','asst_e09','sia_e08'],['x3_e01','x1_e13','x2_e09']),('3_3',p33,T3,['sia_e12','fly_e07','moa_e10'],['x2_e04','x3_e09','x1_e01']),
('3_4',p34,T3,['moa_e19','doc_e07','sia_e09'],['x1_e04','x2_e01','x3_e04']),('3_5',p35,T3,['sia_e07','robo_e12','moa_e12'],['x3_e16','x1_e01','x2_e09']),('3_6',p36,T3,['moa_e01','doc_e12','sia_e01'],['x1_e01','x2_e16','x3_e01'])]
for n,(key,prop,tone,cast,xs) in enumerate(S):
    im,d=room(tone,n+1); glow(im,200,84,130,mix(tone,(255,255,255),.35),.35); d=ImageDraw.Draw(im); prop(im,d); d=ImageDraw.Draw(im)
    base=196; big=len(cast)>3
    pos=[40,104,166,232,296,360] if big else [70,200,330]
    xp=[72,200,328] if big else [134,266,26]
    def put(k,cx,h,b,flip=False):
        s=spr(k,h,flip)
        if k[0]=='x':
            o=Image.new('RGBA',(s.width+2,s.height+1)); a=s.getchannel('A'); c=Image.new('RGBA',s.size,(150,140,200,255))
            for dx,dy in((0,1),(2,1),(1,0)): o.paste(c,(dx,dy),a)
            o.paste(s,(1,1),s); s=o
        im.paste(s,(int(cx-s.width/2),b-s.height),s)
    if big:
        pass
    for k,x in zip(cast,pos): put(k,x,(58 if k[:3] in('fly','rob') else 72) if big else (74 if k[:3] in('fly','rob') else 88),base,flip=(k[:3]=='fly' and x>200))
    d.rectangle((0,188,W,H),fill=mix(WD,DK,.25)); d.rectangle((0,188,W,193),fill=mix(WD,(255,255,255),.22)); d.line((0,194,W,194),fill=mix(WD,(0,0,0),.5))
    for x in range(20,W,54): d.line((x,196,x,H),fill=mix(WD,DK,.5)); d.line((x+7,206,x+30,206),fill=mix(WD,DK,.36)); d.line((x+12,215,x+40,215),fill=mix(WD,DK,.36))
    for k,x in zip(xs,[72,200,328] if big else [134,266,376]): put(k,x,36 if big else 46,212 if big else 206)
    if not big:
        paper(d,20,180,24,10,PA,2)
    px=im.load()
    for y in range(H):
        for x in range(W):
            v=max(0,(abs(x-200)/200)**3*.5+(.35*(1-y/24) if y<24 else 0))
            if v>.02: px[x,y]=mix(px[x,y],(8,8,16),min(.6,v))
    big_=im.resize((1600,900),Image.NEAREST); big_.save(f'{OUT}/cover_{key}.webp',quality=86,method=6); im.resize((800,450),Image.NEAREST).save(f'{OUT}/cover_{key}_800.webp',quality=86,method=6)
    im.crop((0,7,400,217)).resize((1200,630),Image.NEAREST).save(f'{OUT}/og_{key}.jpg',quality=86)
print('표지',len(S),'장')
