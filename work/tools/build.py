"""build.py : text/*.txt -> build/exe.bin (patched SLPM). subs format: '#ID' then 'start end|line1/line2' (seconds)"""
import struct,sys,re,glob,os,collections
sys.path.insert(0,'work/tools'); sys.path.append('work/tools')
from PIL import Image,ImageDraw,ImageFont
W='work/'; B=0x80010000; FREE,END=0x80059878,0x80082744
FT=ImageFont.truetype('C:/Windows/Fonts/tahoma.ttf',11); GH=12
def glyphs():
    ws,gs=[],[]
    for c in range(32,160):
        ch={128:'\u25b2',129:'\u25bc',130:'\u25cf'}.get(c) or (chr(c) if c<127 else None)
        rows=[0]*GH; w=0
        if ch and c<127:
            im=Image.new('1',(24,20)); D=ImageDraw.Draw(im); D.fontmode='1'; D.text((3,0),ch,font=FT,fill=1); bb=im.getbbox(); w=round(FT.getlength(ch))
            if bb:
                assert bb[0]>=2 and bb[1]>=2 and bb[3]<=GH+2,(ch,bb); off=min(3,bb[0])
                if bb[0]<3: w+=1
                w=max(w,bb[2]-off+1)
                for y in range(GH):
                    for x in range(16):
                        if im.getpixel((x+off,y+2)): rows[y]|=0x8000>>x
        elif ch:
            w=16
            for y in range(8 if c<130 else 9):
                n=y if c==128 else 7-y
                for x in range(16):
                    if (c<130 and abs(x-7)<=n) or (c==130 and (x-5)**2+(y-4)**2<=18): rows[y+2]|=0x8000>>x
            if c==130: w=13
        ws.append(w); gs+=rows
    return ws,gs
GWT,GBT=glyphs()
def width(s): return sum(GWT[ord(c)-32] for c in s)
ST=str.maketrans({'’':"'",'‘':"'",'“':'"','”':'"','…':'...','—':'--','–':'-','é':'e'})
def enc(s): return s.translate(ST).replace('●','\x82')
def loadexe():
    r={}
    for l in open(W+'text/exe.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if '|' in l: a,t=l.split('|',1); r[int(a,16)]=t
    return r
def vxmap():
    """bank clip name -> list of engine keys"""
    M=collections.defaultdict(list); al={}
    for l in open(W+'clips/vx.txt'):
        p=l.split()
        if p[1]=='=': al[p[0]]=p[2]
    for p in sorted(glob.glob(W+'orig/d*/VX/OFF*.VX')):
        p=p.replace('\\','/'); dn=p.split('/orig/d')[1][0]; b=os.path.basename(p)[:-3]
        v=open(p,'rb').read()[4:]; f,=struct.unpack_from('<I',v,12); ps,=struct.unpack_from('<H',v,18)
        for g in range(ps):
            for t in range(16):
                x=2080+g*512+t*32; vg,=struct.unpack_from('<h',v,x+22)
                if vg>0:
                    n=f'{dn}_{b}_{vg:02}'
                    for note in range(v[x+6],v[x+7]+1):
                        k=(f,g,note)
                        if k not in M[al.get(n,n)]: M[al.get(n,n)].append(k)
    return M
def wrap(t,maxw=302):
    """automatic two-line balance unless '/' given"""
    if ' / ' in t: L=t.split(' / ')
    elif width(t)<=maxw: L=[t]
    else:
        ws=t.split(' '); best=None
        for i in range(1,len(ws)):
            a,b=' '.join(ws[:i]),' '.join(ws[i:]); m=max(width(a),width(b))
            if best is None or m<best[0]: best=(m,a,b)
        L=[best[1],best[2]]
    return L
import json
SC=json.load(open(W+'clips/script.json',encoding='utf8')); FASTL=[]
def loadsubs(errs):
    S={}; k=None
    for fn in sorted(glob.glob(W+'text/subs*.txt')):
        for ln,l in enumerate(open(fn,encoding='utf8'),1):
            l=l.rstrip()
            if not l or l.startswith(';'): continue
            if l[0]=='#': k=l[1:].split()[0]; assert k not in S,(fn,ln,k); S[k]=[]; continue
            m=re.match(r'(\d+\.\d*) (\d+\.\d*)\|(.*)',l); q=re.match(r'(\d+)(?:-(\d+))?\|(.*)',l)
            if m: a,b,t=float(m[1]),float(m[2]),m[3]
            elif q and k in SC and int(q[2] or q[1])<=len(SC[k]) and int(q[1])>0: a=SC[k][int(q[1])-1][0]; b=SC[k][int(q[2] or q[1])-1][1]; t=q[3]
            else: errs.append((fn,ln,l)); continue
            ps=t.split(' // '); n=sum(map(len,ps)); b=max(b,a+.4*len(ps))
            for t in ps:
                z=a+(b-a)*len(t)/n if len(ps)>1 else b; n-=len(t); L=wrap(enc(t.strip()))
                if len(L)>2 or max(map(width,L))>302: errs.append((os.path.basename(fn),ln,'too long',max(map(width,L)),l))
                S[k].append([a,z,'\n'.join(L)]); a=z; ps=ps[1:]
    dur={l.split()[0]:int(l.split()[1])/15 for l in open(W+'clips/index.txt')}
    for k,c in S.items():
        c.sort(); D=dur.get(k.rstrip('R'),0)
        for x,y in zip(c,c[1:]+[[max(D,c[-1][1]+2),0,'']]):
            x[1]=min(y[0],max(x[1]+.4,x[0]+.8+len(x[2])/20))
            if len(x[2])/max(.1,x[1]-x[0])>24: FASTL.append((k,round(x[0],1),round(x[1]-x[0],1),x[2]))
    return S
def bpe(ts):
    seqs=[list(t.encode('ascii')) for t in ts]; P=[]
    for t in range(128,256):
        c=collections.Counter()
        for s in seqs: c.update(zip(s,s[1:]))
        if not c: break
        (a,b),n=c.most_common(1)[0]
        if n<3: break
        P.append((a,b)); 
        for i,s in enumerate(seqs):
            o=[];j=0
            while j<len(s):
                if j+1<len(s) and s[j]==a and s[j+1]==b: o.append(t); j+=2
                else: o.append(s[j]); j+=1
            seqs[i]=o
    return [bytes(s) for s in seqs],bytes(x for p in P for x in p).ljust(256,b'?')
def build():
    from mipscc import build as cc
    errs=[]; d=bytearray(open(W+'orig/d1/SLPM_861.35','rb').read()); H=0x800
    def put(a,b): d[a-B+H:a-B+H+len(b)]=b
    def w32(a,v): put(a,struct.pack('<I',v&0xffffffff))
    # --- strings
    E=loadexe(); stri=[]; strs=b''; lims={}
    for a,t in E.items():
        t=enc(t); lab=t[0]=='*'; t=t[1:] if lab else t
        e=d.index(b'\0',a-B+H)-(a-B+H); room=(e+4)//4*4
        lim=288 if a<0x80010684 else 240
        if '@' not in t and width(t)>lim: errs.append(('exe',hex(a),width(t),t))
        s=re.sub(r'@(\d+)@',lambda m:'\x02'+chr(int(m[1])+1),t)
        if lab:
            x=(48-width(t))//2
            if x<0: errs.append(('label',t,width(t))); x=0
            s='\x02'+chr(x+1)+s
        pad=3 if lab else 0; N=e//2; un=7 if 0x8001051c<=a<=0x80010654 else 8 if 0x800128d4<=a<=0x80012aa0 else 0
        if un:
            off=un*N-(5 if un==7 else 0)-width(t)//2
            if off<0 or off+width(t)>288: errs.append(('msg',hex(a),off,width(t),t)); off=max(off,0)
            s=('\x02'+chr(min(off,254)+1))+s; pad=2*N-3
        n=len(stri); stri.append(len(strs)); strs+=s.encode('latin1')+b'\0'
        st=bytes([1,(n&127)|128,(n>>7)|128])+b'\3'*pad
        assert len(st)<room or len(st)<=e,(hex(a),t,room); put(a,st+b'\0')
    ti='Ｅｕｒａｓｉａ　Ｅｘｐｒｅｓｓ'.encode('cp932'); assert len(ti)==30; put(0x80010a34,ti)
    # --- subtitles
    S=loadsubs(errs); vm=vxmap()
    for mul in range(1,4000,2):
        ks=set(); ok=True
        for n,l in vm.items():
            for f,g,note in l:
                k=((f>>4)*mul+(g<<5)+note)&0x7fff
                if k in ks: ok=False
                ks.add(k)
        if ok: break
    assert ok
    K={}
    for n,c in S.items():
        c=sorted(c)
        for (s,e,t),(s2,_,_) in zip(c,c[1:]):
            if e>s2+.01: errs.append(('overlap',n,s,e,s2))
        if n.startswith('FB'): ks=[0x4000+int(n[2:])]
        elif 'OFF' in n: ks=[0x8000|(((f>>4)*mul+(g<<5)+note)&0x7fff) for f,g,note in vm[n]]
        elif n[-1]=='R': ks=[int(n[:-1])+2000]
        elif '_' in n: ks=[int(n.split('_')[0])]; errs.append(('variant',n))
        else: ks=[int(n)]
        for k in ks: assert k not in K; K[k]=c
    uniq={}
    texts=sorted({t for c in K.values() for _,_,t in c}); cod,pair=bpe(texts); T=dict(zip(texts,cod))
    blob=bytearray(); keys=[]
    for k in sorted(K):
        i=id(K[k])
        if i not in uniq:
            if len(blob)&1: blob+=b'\0'
            uniq[i]=len(blob)//2
            for s,e,t in K[k]:
                a=round(s*15); n=max(1,min(255,round((e*15-a)/2))); blob+=struct.pack('<HB',a,n)+T[t]+b'\0'
            blob+=b'\xff\xff'
        keys+=[k,uniq[i]]
    assert max(keys[1::2]+[0])<65536
    # --- code
    syms=dict(LoadImage=0x8003e350,DrawSync=0x8003e0a4,ClearImage=0x8003e228,VSync=0x80047d08,ActBuf=0x800422e8,KeyOn=0x8004e648,CdMix=0x80043d00,FbStart=0x8001d760,FbFind=0x8001d68c,SortSp=0x80041c18,UtKeyOn=0x8004edc8,PAD=0x800a46c0,NEWPAD=0x800a4744,DBGON=0x800a3f14,DBGVIEW=0x800a4748,DbgFlip=0x80014ccc,CLIP=0x801555b0,OFS=0x801555ac,KeyStat=0x80055818,Present=0x8001bc28,
      OT=0x800a50d8,MNAME=0x800b3560,FRAME=0x800a477c,FBPLAY=0x800a47c0,VABP=0x80148548,SHADOW=0x800a47d2,VIDTBL=0)
    tab=[('GW',bytes(GWT)),('GB',struct.pack(f'<{len(GBT)}H',*GBT)),('PAIR',pair),('STRI',struct.pack(f'<{len(stri)}H',*stri)),('STRS',strs),('NKEYS',struct.pack('<i',len(keys)//2)),('KEYS',struct.pack(f'<{len(keys)}H',*keys)),('BLOB',bytes(blob))]
    src=open(W+'src/eng.c').read().replace('VMUL',str(mul)); open(W+'build/eng.c','w').write(src)
    o=FREE; data=b''
    for n,b in tab: syms[n]=o; b=b+bytes(-len(b)%4); data+=b; o+=len(b)
    code,lab=cc(W+'build/eng.c',o,syms); data+=code; end=FREE+len(data)
    put(FREE,data); print('free region used',len(data),'of',END-FREE,'blob',len(blob),'text raw',sum(map(len,texts)),'code',len(code),'cues',sum(map(len,S.values())))
    assert end<=END
    jal=lambda t:0x0c000000|(t>>2&0x3ffffff)
    def hook(a,old,new):
        assert struct.unpack_from('<I',d,a-B+H)[0]==jal(old),hex(a); w32(a,jal(new))
    w32(0x8001db54,0x08000000|(lab['draw']>>2&0x3ffffff)); w32(0x8001db58,0)
    hook(0x8001bdf8,0x8003e0a4,lab['frame'])
    w32(0x80014714,0)   # debug view changes are done in frame()
    w32(0x80018164,0)   # no MoveImage 'gap closing' after the full-width disc digit
    hook(0x8001d9ac,0x80043d00,lab['mix'])
    hook(0x8001cc44,0x80055818,lab['waitv']); w32(0x8001cc48,0x02002021); w32(0x8001cc4c,0x10000003)   # move a0,s0 ; b 0x8001cc5c
    for a in(0x8001cb38,0x8001cc1c): hook(a,0x8004edc8,lab['utkeyon'])
    for a in(0x8001ca60,0x8001ca94,0x8001cad4): hook(a,0x8004e648,lab['keyon'])
    for a in(0x80028d74,0x80028fdc): hook(a,0x8001d68c,lab['fbfind'])
    for a in(0x80028d80,0x80029018): hook(a,0x8001d760,lab['fbstart'])
    json.dump({k:v for k,v in lab.items() if isinstance(v,int)},open(W+'sym.json','w'))
    open(W+'build/exe.bin','wb').write(d)
    for e in errs: print('ERR',*e)
    print('fast lines',len(FASTL)); print(*FASTL[:int(os.environ.get('FASTN',0))],sep='\n')
    return lab
if __name__=='__main__': os.makedirs(W+'build',exist_ok=True); lab=build(); print({k:hex(v) for k,v in lab.items() if not k.startswith('$')})
