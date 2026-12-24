"""Encode redrawn pages of a BSS into build/BS, each item keeping its own offset and size. use: put(name,{index:image},w,h)"""
import sys; sys.path[:0]=['work/tools','work/pic']
import struct,os
from bs import *; from draw import *; from bsenc import enc
W='work/'
def raw(name): return open(W+f'orig/d1/BS/{name}.BSS','rb').read()
def put(name,ims,w=288,h=176,out=None):
    d=bytearray(raw(name)); it=arc(bytes(d)); n=len(it); off=struct.unpack_from(f'<{n}I',d,4); sh=[]
    for i,im in sorted(ims.items()):
        W0,H0=im.size; b,q=enc(im,len(it[i])); assert len(b)<=len(it[i])
        o=4+4*n+off[i]; d[o:o+len(it[i])]=b.ljust(len(it[i]),b'\0'); sh.append((i,q,dec(b,W0,H0)))
    os.makedirs(W+'build/BS',exist_ok=True); open(W+f'build/BS/{name}.BSS','wb').write(d); return sh
def sheet(sh,name,per=6,k=2.5):
    for s in range(0,len(sh),per):
        t=sh[s:s+per]; w,h=t[0][2].size; w=int(w*k); h=int(h*k); m=Image.new('RGB',(2*w,(per//2)*h))
        for j,(i,q,im) in enumerate(t):
            x=im.resize((w,h),1); ImageDraw.Draw(x).text((3,2),f'{name}{i} q{q}',fill='magenta'); m.paste(x,(j%2*w,j//2*h))
        m.save(W+f'shots/n_{name}_{s//per}.png')
