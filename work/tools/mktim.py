from mkpg import *; import tim,cv2
F_=F
import cv2,numpy as np,struct,os
from mkmisc import logo
SP=W+'orig/d1/SPR/'; OUT=W+'build/SPR/'
def load(f): d=bytearray(open(SP+f,'rb').read()); n=struct.unpack_from('<I',d)[0]; o=list(struct.unpack_from(f'<{n}I',d,4)); return d,[4+4*n+x for x in o]
def save(f,d): os.makedirs(os.path.dirname(OUT+f),exist_ok=True); open(OUT+f,'wb').write(d); assert len(d)==os.path.getsize(SP+f)
def rep(d,o,im,thr=6):
    """write im over TIM at o, only where it differs"""
    t=tim.parse(d,o); old=np.array(tim.render(t).convert('RGB')).astype(int); new=np.array(im.convert('RGB')).astype(int); m=abs(new-old).sum(-1)>thr; h,w=m.shape
    if t['bpp']==16:
        px=np.frombuffer(bytes(d[t['ofs']:t['ofs']+w*h*2]),'<u2').reshape(h,w).copy(); v=(new+4).clip(0,255)>>3; q=(v[...,0]|v[...,1]<<5|v[...,2]<<10)|(px&0x8000); q[q==0]=0x421; px[m]=q[m]; d[t['ofs']:t['ofs']+w*h*2]=px.astype('<u2').tobytes()
    else:
        c=t['clut'].reshape(-1); p=tim.rgb(c).astype(int); ok=np.where(c!=0)[0]; ix=t['img'].copy(); ys,xs=np.where(m)
        if len(ys):
            q=new[ys,xs]; e=((q[:,None]-p[ok][None])**2@np.array([3,6,1])); ix[ys,xs]=ok[e.argmin(1)]
        d[t['ofs']:t['ofs']+w*h]=ix.astype('u1').tobytes()
    return tim.render(tim.parse(d,o)).convert('RGB')
def get(d,o): return tim.render(tim.parse(d,o)).convert('RGB')
def mode(im,b): c=im.crop(b).getcolors(9999); return max(c)[1]
SH=[]
NEW=dec(arc(open(W+'build/BS/EDLOGO.BSS','rb').read())[0],320,240); OLD=dec(arc(raw('EDLOGO'))[0],320,240)
# title
d,o=load('OPEN.TMS'); im=get(d,o[3]); r=cv2.matchTemplate(np.array(im),np.array(OLD.crop((70,82,242,140))),cv2.TM_CCOEFF_NORMED); y,x=np.unravel_index(r.argmax(),r.shape); print('logo at',x,y,r.max())
dx,dy=int(x)-70,int(y)-82; im=logo(im,(70+dx,82+dy,242+dx,113+dy),(129+dx,122+dy,197+dx,139+dy)); SH.append(rep(d,o[3],im)); save('OPEN.TMS',d)
# controls
d,o=load('KEY.TMS'); O=['Enter / Look outside','OK','OK / ZOOM UP']; X=['Leave / Cancel','Cancel','Cancel / Back']; L=['Turn left / right','Choose person','Next item / page']
R0=[['Forward / Enter room','Look / Move cursor',''],['Back / Leave room','Look / Move cursor',''],L,O,X,['Look at MEMO','',''],['','MOVIE SKIP',''],['Look at ITEMS','',''],['To OPTION MENU','','']]
for k,ex in ((5,[['','','Turn page'],['','','']]),(6,[O,X]),(7,[L,['Look at MEMO','','']])):
    im=get(d,o[k])
    for i,row in enumerate([['CORRIDOR','TALK','ITEM']]+R0+ex):
        for j,s in enumerate(row):
            if not s or s in('ITEM','MOVIE SKIP'): continue
            b=(29+84*j,4+12*i,107+84*j,13+12*i); c=mode(im,b); ImageDraw.Draw(im).rectangle((b[0]-1,b[1],b[2],b[3]),fill=c); text(im,(b[0]-1,b[1]-1.6,80,12),'^'+s,font='arial.ttf' ,size=9,smin=7,color=(245,245,245),vc=True)
    SH.append(rep(d,o[k],im))
save('KEY.TMS',d)
# name plates
d,o=load('SPCAL.TMS')
N={5:('KYOKO TAMIYA','Kanako Enomoto'),10:('SANAE DOIHARA','Kyoko Fukada'),11:('TSUBASA KATAOKA','Mami Higashiyama'),13:('CHINATSU MORISAWA','Ai Katoh'),16:('HARUKA SANO','Erika Mabuchi'),19:('MAYUMI YAMAJI','Reika Nakajima'),22:('YUKINO WADA','Chiharu Niiyama'),25:('MACHIKO YOSHIKAWA','Mikiyo Ohno'),32:('KAORU IBUKI','Yoko Saito'),33:('AMIKO HONGO','Hitomi Sato'),36:('KOICHI NISHIKURA','Hiromasa Taguchi')}
blank=get(d,o[21])
for k,(a,b) in N.items():
    im=blank.copy(); text(im,(9,9,107,18),'^'+a,font='arialbd.ttf',size=11.5,color=(14,36,28),vc=True); text(im,(45,45,70,12),'^'+b,font='arialbd.ttf',size=9,color=(14,36,28),vc=True); 
    old=get(d,o[k]); full=old.copy(); full.paste(im.crop((8,7,117,31)),(8,7)); full.paste(im.crop((42,44,120,62)),(42,44)); SH.append(rep(d,o[k],full))
im=get(d,o[0]); r=NEW.resize((120,90),Image.LANCZOS); ro=OLD.resize((120,90),Image.LANCZOS); m=cv2.matchTemplate(np.array(im),np.array(ro.crop((26,30,92,54))),cv2.TM_CCOEFF_NORMED); y,x=np.unravel_index(m.argmax(),m.shape); print('small',x-26,y-30,m.max()); im.paste(r.crop((26,30,92,54)),(int(x),int(y))); SH.append(rep(d,o[0],im)); save('SPCAL.TMS',d)
# struck-out notes
import random; random.seed(3); d,o=load('SMP.TMS')
for k,n,x,y,rows in ((0,10,14,46,[(8,88,11)]),(1,40,202,8,[(2,34,11)]),(2,22,12,24,[(1,80,8),(1,56,21),(7,76,40)])):
    t=get(d,o[k]); w,h=t.size; im=dec(open(W+f'build/SM/SM{n:02}.BS','rb').read()).crop((x,y,x+w,y+h)); B=Image.new('L',(w*4,h*4),0); D=ImageDraw.Draw(B)
    for a,b,c in rows:
        P=[(a*4+i*10,(c+(-4 if i%2 else 4)+random.uniform(-1,1))*4) for i in range(int((b-a)*4/10)+1)]; D.line(P,fill=255,width=4)
    im.paste(Image.new('RGB',(w,h),(60,75,185)),(0,0),B.resize((w,h),Image.BOX)); SH.append(rep(d,o[k],im))
save('SMP.TMS',d)
# items lying on the table: warp the new cover on
S=cv2.SIFT_create(contrastThreshold=.01)
PT={('ITEM03',1):([(23,30),(268,30),(84.4,86.6),(188,86.6),(163,150.5),(262,150.5)],[(41,35.7),(149,34),(67.7,58),(114.7,58.5),(103.5,85),(149.2,83)]),
('ITEM03',2):([(23,30),(268,30),(84.4,86.6),(188,86.6),(163,150.5),(262,150.5)],[(45,38.5),(143.7,37),(68.7,56.5),(112.5,56),(103,78),(146.7,76.5)]),
('ITEM07',2):([(12.8,14),(171,14),(131,80),(259,80),(159,137),(234,137),(58,156),(233,156)],[(23,40),(101,36.5),(80.7,56.7),(148.7,60.5),(95.7,78),(140,80.7),(36,86.5),(140.5,86.5)])}
RC={'ITEM03':[(18,22,276,40),(68,72,222,104),(128,138,280,160)],'ITEM04':[(95,47,250,60),(80,99,250,113),(44,129,252,153)],'ITEM04A':[(95,47,250,60),(80,99,250,113),(44,129,252,153)],'ITEM07':[(8,3,252,25),(128,64,266,96),(136,127,250,145)]}
RIB=[(222,170),(280,128),(288,128),(288,154),(258,176),(222,176)]
def item(f,name,idx,old,new):
    d,o=load(f'ITEM/{f}.TMS'); up=lambda i,k: cv2.resize(np.array(i),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    for k in range(3):
        im=get(d,o[k])
        if (f,k) in PT: u,v=PT[f,k]; H,_=cv2.findHomography(np.float32(u)*3+1,np.float32(v)*3+1,0)
        else:
            a=cv2.cvtColor(up(old,3),cv2.COLOR_RGB2GRAY); b=cv2.cvtColor(up(im,3),cv2.COLOR_RGB2GRAY); ka,da=S.detectAndCompute(a,None); kb,db=S.detectAndCompute(b,None)
            g=[m for m,n in cv2.BFMatcher().knnMatch(da,db,k=2) if m.distance<.8*n.distance]; H,ms=cv2.findHomography(np.float32([ka[m.queryIdx].pt for m in g]),np.float32([kb[m.trainIdx].pt for m in g]),cv2.RANSAC,5)
        sz=(im.width*3,im.height*3); dn=lambda z: cv2.resize(z,im.size,interpolation=cv2.INTER_AREA); wp=lambda z: dn(cv2.warpPerspective(z,H,sz,flags=cv2.INTER_AREA))
        zone=Image.new('L',(288,176),0); D=ImageDraw.Draw(zone); F=np.array(im)
        if f=='ITEM06':
            h,w=F.shape[:2]; X=F.astype(int); teal=((X[...,1]>95)&(X[...,1]>X[...,0]+60)&(X[...,2]>X[...,0]+50)).astype('u1'); teal[:,:120]=0; teal[:46]=0
            hull=cv2.morphologyEx(np.pad(teal,((0,12),(0,12)),mode='edge'),cv2.MORPH_CLOSE,np.ones((11,11),'u1'))[:h,:w]; hull[(X[...,0]>150)&(X[...,1]<190)]=0
            hull&=~((X[...,2]>X[...,1]+30)).astype('u1'); col=np.median(F[teal>0],0); out=F.copy(); br=(hull>0)&(X[...,0]>col[0]+14); br=(cv2.dilate(br.astype('u1'),np.ones((3,3),'u1'))>0)&(hull>0); out[br]=col
            cx,cy,an=((166,78,33),(166,76,34),(168,72,37))[k]; T=Image.new('L',(60*4,14*4),0); f9=F_('arialbd.ttf',36); lw=f9.getlength('ENGLISH'); ImageDraw.Draw(T).text((120-lw/2,4),'ENGLISH',font=f9,fill=255); T=T.rotate(an,expand=True,resample=Image.BICUBIC); T=T.resize((T.width//4,T.height//4),Image.BOX); I=Image.fromarray(out); I.paste(Image.new('RGB',T.size,(235,248,248)),(cx-T.width//2,cy-T.height//2),T); out=np.array(I)
        else:
            for r in RC[f]: D.rectangle(r,fill=255)
            z=wp(up(zone,3))>60; z=cv2.dilate(z.astype('u1'),np.ones((3 if f=='ITEM03' or (f,k)==('ITEM07',2) else 1,3),'u1')); g=cv2.cvtColor(F,cv2.COLOR_RGB2GRAY).astype(int); mx=cv2.dilate(cv2.medianBlur(F,3),np.ones((9,9),'u1')); mx=cv2.cvtColor(mx,cv2.COLOR_RGB2GRAY).astype(int)
            paper=cv2.erode((cv2.morphologyEx(g.astype('u1'),cv2.MORPH_CLOSE,np.ones((13,13),'u1'))>150).astype('u1'),np.ones((3,3),'u1'))
            m=cv2.dilate(((mx-g>9)&(z>0)).astype('u1'),np.ones((3,3),'u1'))&z&paper; v=cv2.GaussianBlur(cv2.dilate(cv2.medianBlur(F,3),np.ones((13,3),'u1')),(0,0),1.2); e=np.where(m[...,None]>0,v,F).astype(float)
            nw=np.array(new).astype(float); bg=nw.reshape(-1,3); bg=np.median(bg,0); ra=np.clip(nw/bg,0,1); Z=np.array(zone)>0; ra[~Z]=1; r3=wp((up(Image.fromarray((ra*255).astype('u1')),3))) .astype(float)/255; inside=wp(np.full((528,864),255,'u1'))>200; r3[~inside]=1; r3=np.clip(r3/.98,0,1); out=(e*r3).clip(0,255).astype('u1')
        SH.append(rep(d,o[k],Image.fromarray(out)))
    save(f'ITEM/{f}.TMS',d)
B=lambda n,i,s: dec(arc(open(W+(f'build/BS/{n}.BSS' if s else f'orig/d1/BS/{n}.BSS'),'rb').read())[i])
for f,n in (('ITEM03','SIBOU'),('ITEM04','RIREKI1'),('ITEM04A','RIREKI2'),('ITEM06','PASS'),('ITEM07','SIORI1')): item(f,n,0,B(n,0,0),B(n,0,1))
def envelope():
    """the letter peeking out of the envelope"""
    d,o=load('ITEM/ITEM05.TMS')
    def put(I,t,x,y,an,sz,col,clip):
        f=F_('comic.ttf',sz*4); L=Image.new('L',(int(f.getlength(t))+8,sz*7),0); ImageDraw.Draw(L).text((2,0),t,font=f,fill=255); w0,h0=L.size; R=L.rotate(an,expand=True,resample=Image.BICUBIC)
        import math; a=math.radians(an); oy=max(0,w0*math.sin(a)); ox=max(0,-h0*math.sin(a)) if an<0 else 0; M=Image.new('L',(I.width*4,I.height*4),0); M.paste(R,(int(x*4-ox),int(y*4-oy))); M=np.array(M.resize(I.size,Image.BOX)); M[~clip]=0
        I.paste(Image.new('RGB',I.size,col),(0,0),Image.fromarray(M))
    for k,z,an,sz,ls in((0,[(28,32),(118,62),(93,75),(60,70),(25,42)],-17,8,[("Dear Tsubasa,",32,34),("I hear you're helping",36,47)]),(1,[(32,43),(120,57),(95,66),(62,63),(38,49)],-8,7,[("Dear Tsubasa,",41,44),("I hear you're",50,53)])):
        im=get(d,o[k]); a=np.array(im); P=Image.new('L',im.size,0); ImageDraw.Draw(P).polygon(z,fill=255); P=np.array(P)>0; pp=np.median(a[P],0); lum=a.astype(int).sum(-1)
        paper=(abs(a.astype(int)-pp).sum(-1)<40)&P; ink=P&(lum<pp.sum()-60); ink=(cv2.dilate(ink.astype('u1'),np.ones((3,3),'u1'))>0)&P&~((a[...,0].astype(int)-a[...,1])>12); clip=cv2.erode(cv2.morphologyEx((paper|ink).astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1')),np.ones((2,2),'u1'))>0
        a[ink]=pp; I=Image.fromarray(a)
        for t,x,y in ls: put(I,t,x,y,an,sz,(30,30,30),clip)
        SH.append(rep(d,o[k],I))
    save('ITEM/ITEM05.TMS',d)
envelope()
m=Image.new('RGB',(1560,3000)); x=y=h=0
for im in SH:
    k=2; im=im.resize((im.width*k,im.height*k),0)
    if x+im.width>1560: x=0;y+=h+4;h=0
    m.paste(im,(x,y)); x+=im.width+4; h=max(h,im.height)
m.crop((0,0,1560,y+h)).save(W+'shots/n_tim.png'); print(y+h)
