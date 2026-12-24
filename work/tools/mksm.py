import sys; sys.path[:0]=['work/tools','work/pic']
from bs import *; from draw import *; from masks import *; from bsenc import enc; import sm,os,struct
def orig(n): return open(f'work/orig/d1/BS/SM{1 if n<21 else 2}/SM{n:02}.BS','rb').read()
BG=dec(open('work/orig/d1/BS/SM1/MEMOBG.BS','rb').read())
def page(n):
    if n in(1,41):
        im=dec(orig(n))
        if n==1: im.paste(BG.crop((146,0,288,176)),(146,0))
    else: im=BG.copy()
    for r in sm.KEEP.get(n,[]): o=dec(orig(n)); im.paste(o.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),r[:2])
    for r,t in sm.S.get(n,[]):
        if isinstance(r,int): e,x,y,w,h=ent[r]; r=(x+1,y,w-2,h-1)
        text(im,r,t,size=12.5 if isinstance(r,tuple) and r[1]<12 and len(t)<30 else 11,smin=8)
    if n==4: ImageDraw.Draw(im).rounded_rectangle([154,86,282,152],5,outline=COL['k'])
    return im
if __name__=='__main__':
    os.makedirs('work/build/SM',exist_ok=True); I=[]
    for n in range(1,41):
        im=page(n); lim=len(orig(n)); b,q=enc(im,lim); open(f'work/build/SM/SM{n:02}.BS','wb').write(b.ljust(lim,b'\0')); I.append((n,q,dec(b).resize((720,440),1)))
    for s in range(0,40,6):
        m=Image.new('RGB',(1440,1320))
        for j,(n,q,i) in enumerate(I[s:s+6]):
            D=ImageDraw.Draw(i)
            for k in pages()[n-1]:
                e,x,y,w,h=ent[k]
                if x>=0 and w: D.rectangle([x*2.5,y*2.5,(x+w)*2.5,(y+h)*2.5],outline=(255,190,190))
            D.text((330,2),f'SM{n} q{q}',fill='magenta'); m.paste(i,(j%2*720,j//2*440))
        m.save(f'work/shots/nm{s//6}.png')
