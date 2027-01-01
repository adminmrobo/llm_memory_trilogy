# -*- coding: utf-8 -*-
"""GPT로 그린 그림(out 폴더의 PNG)을 사이트용 크기로 바꿔 넣는다.
  python3 _build/import_gpt.py <out 폴더>
표지: cover_* 1600x900, _800 사본, og_* 1200x630 / 본문: art_* 1200x675, _800 사본"""
import os,sys,glob
from PIL import Image
SRC=sys.argv[1]; OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','img'); L=Image.LANCZOS
def wide(im):
    w,h=im.size; nh=round(w*9/16)
    if nh<=h: t=(h-nh)//2; return im.crop((0,t,w,t+nh))
    nw=round(h*16/9); x=(w-nw)//2; return im.crop((x,0,x+nw,h))
n=0
for p in sorted(glob.glob(os.path.join(SRC,'*.png'))):
    k=os.path.splitext(os.path.basename(p))[0]; im=wide(Image.open(p).convert('RGB')); big=(1600,900) if k.startswith('cover_') else (1200,675)
    im.resize(big,L).save(f'{OUT}/{k}.webp',quality=86,method=6); im.resize((800,450),L).save(f'{OUT}/{k}_800.webp',quality=84,method=6)
    if k.startswith('cover_'): im.resize((1200,675),L).crop((0,18,1200,648)).save(f'{OUT}/og_{k[6:]}.jpg',quality=88)
    n+=1
print('그림 반영',n)
