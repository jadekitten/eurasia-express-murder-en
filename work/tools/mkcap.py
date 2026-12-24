"""English name captions under the yearbook photos of the title screen (run after mktim.py)"""
import sys; sys.path.insert(0,'work/tools')
from bs import *; import tim,cv2,math; from PIL import Image,ImageDraw,ImageFont
import re
src=open('work/tools/mktim.py',encoding='utf8').read(); a=src.index('def rep('); exec(src[a:src.index('def get(')])
P='work/build/SPR/OPEN.TMS'; d=bytearray(open(P,'rb').read()); O=arc(open('work/orig/d1/SPR/OPEN.TMS','rb').read())
def offs(b):
    o=[]; p=0
    for x in arc(bytes(b)): p=bytes(b).index(bytes(x),p); o.append(p); p+=4
    return o
o=offs(d); im=tim.render(tim.parse(d,o[3])).convert('RGB'); A=np.array(im); H,W=A.shape[:2]
# name, caption centre, half width, angle, text anchor(l/m/r)
C=[('Haruka',43,128,17,13,'m'),('Kyoko',46,175,15,12,'m'),('Amiko',50,226,18,11,'m'),('Yoko',108,110,14,12,'m'),('Yuri',115,157,14,12,'m'),('Chinatsu',122,209,16,11,'m'),('Sanae',190,135,13,10,'r'),('Mayumi',193,188,18,11,'m'),
 ('Tsubasa',256,120,18,10,'m'),('Yukino',265,172,15,10,'m'),('Yoshikawa',305,17,14,5,'m'),('Megumi',313,63,15,7,'m'),('Tamaki',326,111,13,7,'m'),('',251,73,11,8,'m')]
red=None; btn=np.zeros((H,W),bool); Y,X=np.mgrid[:H,:W]
for cy in(145,173,201): btn|=((X-160)/42)**2+((Y-cy)/10)**2<1
I=A.astype(int); red=(I[...,0]-I[...,2]>90)|(I[...,2]-I[...,0]>15); red=cv2.dilate(red.astype('u1'),np.ones((3,3),'u1'))>0; out=A.copy(); T=[]
for t,cx,cy,hw,an,al in C:
    r=math.radians(an); u=(X-cx)*math.cos(r)-(Y-cy)*math.sin(r); v=(X-cx)*math.sin(r)+(Y-cy)*math.cos(r); box=(abs(u)<hw+2)&(abs(v)<5.2)&~btn&~red
    L=I.sum(-1)/3; hi=np.percentile(L[box],80); ink=box&(L<hi-9)
    if t=='': ink=box&(I[...,0]-I[...,2]>6)
    ink=cv2.dilate(ink.astype('u1'),np.ones((3,3),'u1'))>0; ink&=box; out=cv2.inpaint(out,ink.astype('u1'),3,cv2.INPAINT_TELEA); T.append((t,cx,cy,hw,an,al,box))
R=Image.fromarray(out)
for t,cx,cy,hw,an,al,box in T:
    if not t: continue
    s=8; f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',int(7.6*s)); w=f.getlength(t); k=min(1,(2*hw+1)*s/w); g=Image.new('L',(int(w)+4,11*s),0); ImageDraw.Draw(g).text((2,s),t,font=f,fill=255); g=g.resize((int(g.width*k),g.height)); 
    M=Image.new('L',(W*s,H*s),0) if 0 else Image.new('L',(80*s,40*s),0); M.paste(g,(int(40*s-g.width/2),int(20*s-g.height/2))); M=M.rotate(an,resample=Image.BICUBIC).resize((80,40),Image.BOX)
    F=np.zeros((H+80,W+160),'u1'); F[cy+20:cy+60,cx+40:cx+120]=np.array(M); F=F[40:40+H,80:80+W].copy(); F[btn|red]=0; F=np.minimum(255,F.astype(int)*1.25).astype('u1'); R.paste(Image.new('RGB',(W,H),(74,42,18)),(0,0),Image.fromarray(F))
new=rep(d,o[3],R)
# the highlighted buttons carry a piece of the page around them
base=np.array(tim.render(tim.parse(O[3])).convert('RGB'))
for k in range(3):
    b=np.array(tim.render(tim.parse(d,o[k])).convert('RGB')); bo=np.array(tim.render(tim.parse(O[k])).convert('RGB')); h,w=b.shape[:2]
    m=np.ones((h,w),'u1'); yy,xx=np.mgrid[:h,:w]; m[((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2-1))**2<1.0]=0
    r=cv2.matchTemplate(base,bo,cv2.TM_SQDIFF,mask=np.dstack([m]*3)*255); y,x=np.unravel_index(r.argmin(),r.shape); print('button',k,x,y,r.min())
    c=np.array(new)[y:y+h,x:x+w]; q=(abs(np.array(new).astype(int)-base)[y:y+h,x:x+w].sum(-1)>6)&(((xx-w/2)/(w/2-1))**2+((yy-h/2)/(h/2-2))**2>.98); b[q]=c[q]; rep(d,o[k],Image.fromarray(b))
open(P,'wb').write(d)
new.resize((1280,960),3).save('work/shots/title.png'); m=Image.new('RGB',(84*4*3,88))
for k in range(3): m.paste(tim.render(tim.parse(d,o[k])).convert('RGB').resize((336,88),3),(k*336,0))
m.save('work/shots/btn.png')
