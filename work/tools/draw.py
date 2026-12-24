"""Text layout for redrawn pages. Markup: {r}{b}{k}{g}{p}{o}{y}{w} colours, {u}..{u} underline, line starting '[' and ending ']' = ringed heading, '|x|' prefix = indent x px, '>' prefix = right aligned, '^' = centred"""
import re,functools
from PIL import Image,ImageDraw,ImageFont
COL=dict(k=(38,38,46),r=(205,48,110),b=(48,72,185),g=(50,165,70),p=(135,70,165),o=(215,95,40),y=(130,130,135),w=(255,255,255),d=(20,20,20))
WF='C:/Windows/Fonts/'
@functools.lru_cache(None)
def F(n,s): return ImageFont.truetype(WF+n,s)
SYM='seguisym.ttf'; SS=4
def font_for(c,n): return SYM if c in '→↑↓★※♥●◎○▼⇩⬇♪☆①②③④⑤⑥⑦⑧' else n
def cw(c,n,s): return F(font_for(c,n),s*SS).getlength(c)/SS
def layout(t,w,n,s):
    L=[]; col='k'; ul=False
    for raw in t.split('\n'):
        ind=0; al='<'; box=False
        m=re.match(r'\|(\d+)\|',raw)
        if m: ind=int(m[1]); raw=raw[m.end():]
        m=re.match(r'((?:\{\w\})*)([>^\[])',raw)
        if m:
            if m[2]=='[': box=True; raw=m[1]+''.join(raw[m.end():].rsplit(']',1))
            else: al=m[2]; raw=m[1]+raw[m.end():]
        cur=[];x=ind+(3 if box else 0); words=re.findall(r'(?:\{\w\})*[^ ]*(?:\{\w\})*| ',raw)
        toks=[q for q in re.split(r'( )',raw)]; line=[]; X=x; lines=[]
        for q in toks:
            gl=[]; ww=0; i=0
            while i<len(q):
                m=re.match(r'\{(\w)\}',q[i:])
                if m:
                    if m[1]=='u': ul=not ul
                    else: col=m[1]
                    i+=3; continue
                g=cw(q[i],n,s); gl.append((q[i],col,ul,ww,g)); ww+=g; i+=1
            if X+ww>w+.5 and q!=' ' and line:
                while line and line[-1][0]==' ': line.pop()
                lines.append(line); line=[]; X=x
            if q==' ' and not line: 
                continue
            for c,k,u,dx,g in gl: line.append((c,k,u,X+dx,g))
            X+=ww
        lines.append(line)
        for l in lines:
            W=max([g[3]+g[4] for g in l],default=0); L.append((l,al,box,W))
    return L
def text(im,rect,t,font='comic.ttf',size=11,smin=7,lead=1.18,fit=True,vc=False,errs=None,color=None,bold=0):
    x,y,w,h=rect
    while 1:
        L=layout(t,w,font,size); H=sum(size*lead+(3 if l[2] else 0) for l in L); W=max(l[3] for l in L)
        if (H<=h+1 and W<=w+1) or not fit: break
        if size<=smin:
            print('!! does not fit',rect,repr(t[:50]),round(H),h,round(W),w); break
        size-=.25
    S=Image.new('RGBA',(int(w+8)*SS,int(max(h,H)+10)*SS),(0,0,0,0)); D=ImageDraw.Draw(S); Y=0
    if vc: Y=max(0,(h-H)/2)
    for l,al,box,W in L:
        o=0 if al=='<' else (w-W if al=='>' else (w-W)/2)
        if box: Y+=1.5
        for c,k,u,X,g in l:
            cc=color or COL[k]; f=F(font_for(c,font),size*SS); D.text(((X+o+4)*SS,(Y+4)*SS+size*SS*.95),c,font=f,fill=cc+(255,),anchor='ls',stroke_width=bold)
            if u: D.line([((X+o+4)*SS,(Y+4+size*1.1)*SS),((X+g+o+4)*SS,(Y+4+size*1.1)*SS)],fill=cc+(255,),width=int(.8*SS))
        if box and l: k=color or COL[l[0][1]]; D.rounded_rectangle([(l[0][3]-3+4)*SS,(Y+4-.5)*SS,(W+3+4)*SS,(Y+4+size*lead+.5)*SS],radius=4*SS,outline=k+(255,),width=int(.9*SS))
        Y+=size*lead+(1.5 if box else 0)
    s=S.resize((S.width//SS,S.height//SS),Image.BOX); im.paste(s,(round(x)-4,round(y)-4),s); return size,H
