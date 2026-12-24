"""BS v2 (MDEC still) encoder. enc(img,limit) -> bytes, picks the finest quantiser that fits"""
import numpy as np,struct
T="""0/1 11|1/1 011|0/2 0100|2/1 0101|0/3 00101|4/1 00110|3/1 00111|7/1 000100|6/1 000101|1/2 000110|5/1 000111|2/2 0000100|9/1 0000101|0/4 0000110|8/1 0000111|13/1 00100000|0/6 00100001|12/1 00100010|11/1 00100011|3/2 00100100|1/3 00100101|0/5 00100110|10/1 00100111"""
V={}
for p in T.split('|'): k,c=p.split(); r,l=map(int,k.split('/')); V[r,l]=c
def seq(pre,s):
    for i,k in enumerate(s.split()): r,l=map(int,k.split('/')); V[r,l]=pre+format(i+(8 if len(pre)==6 else 16),'04b' if len(pre)==6 else '05b')
seq('000000','16/1 5/2 0/7 2/3 1/4 15/1 14/1 4/2')
seq('0000000','0/11 8/2 4/3 0/10 2/4 7/2 21/1 20/1 0/9 19/1 18/1 1/5 3/3 0/8 6/2 17/1')
seq('00000000','10/2 9/2 5/3 3/4 2/5 1/7 1/6 0/15 0/14 0/13 0/12 26/1 25/1 24/1 23/1 22/1')
seq('000000000',' '.join(f'0/{i}' for i in range(31,15,-1)))
seq('0000000000',' '.join(f'0/{i}' for i in range(40,31,-1))+' '+' '.join(f'1/{i}' for i in range(14,7,-1)))
seq('00000000000','1/18 1/17 1/16 1/15 6/3 16/2 15/2 14/2 13/2 12/2 11/2 31/1 30/1 29/1 28/1 27/1')
Z=[0,1,8,16,9,2,3,10,17,24,32,25,18,11,4,5,12,19,26,33,40,48,41,34,27,20,13,6,7,14,21,28,35,42,49,56,57,50,43,36,29,22,15,23,30,37,44,51,58,59,52,45,38,31,39,46,53,60,61,54,47,55,62,63]
Q=np.array([2,16,19,22,26,27,29,34,16,16,22,24,27,29,34,37,19,22,26,27,29,34,34,38,22,22,26,27,29,34,37,40,22,26,27,29,32,35,40,48,26,27,29,32,35,40,48,58,26,27,29,34,38,46,56,69,27,29,35,38,46,56,69,83.])[Z]
C=np.array([[np.cos((2*x+1)*u*np.pi/16)*(np.sqrt(1/8) if u==0 else .5) for x in range(8)] for u in range(8)])
def coefs(img):
    a=np.asarray(img.convert('RGB')).astype(float); h,w,_=a.shape; assert h%16==0 and w%16==0
    r,g,b=a[...,0],a[...,1],a[...,2]; y=.299*r+.587*g+.114*b; cb=(b-y)*.5/.886; cr=(r-y)*.5/.701; y=y-128
    sub=lambda c:c.reshape(h//2,2,w//2,2).mean((1,3)); cb,cr=sub(cb),sub(cr); B=[]
    for mx in range(w//16):
        for my in range(h//16):
            s=(slice(my*8,my*8+8),slice(mx*8,mx*8+8)); B+=[cr[s],cb[s]]
            for q in range(4): yy=my*16+(q>>1)*8; xx=mx*16+(q&1)*8; B.append(y[yy:yy+8,xx:xx+8])
    B=np.array(B); return (C@B@C.T).reshape(-1,64)[:,Z]
def encq(D,qs,dz=.42):
    q=Q*qs/8; q[0]=2; L=D/q; L=np.sign(L)*np.floor(np.abs(L)+np.r_[.5,np.full(63,1-dz-.08)]); L[:,0]=np.clip(L[:,0],-512,510); L[:,1:]=np.clip(L[:,1:],-511,511); L=L.astype(int)
    o=[]; n=0
    for b in L:
        o.append(format(b[0]&1023,'010b')); n+=2; p=0
        for i in np.flatnonzero(b[1:])+1:
            l=int(b[i]); r=int(i)-p-1; p=int(i); c=V.get((r,abs(l))); n+=1
            o.append(c+('1' if l<0 else '0') if c else '000001'+format(r,'06b')+format(l&1023,'010b'))
        o.append('10')
    s=''.join(o)+'0111111111'; s+='0'*(-len(s)%32)
    d=int(s,2).to_bytes(len(s)//8,'big'); d=np.frombuffer(d,'>u2').astype('<u2').tobytes()
    return struct.pack('<4H',(n//2+32)//32*32,0x3800,qs,2)+d,n
def enc(img,limit,qmin=1,ncode=0x3400*2):
    D=coefs(img)
    for q in range(qmin,64):
        b,n=encq(D,q)
        if len(b)<=limit and n<ncode-64: return b+bytes(-len(b)%4),q
    raise SystemExit('cannot fit')
if __name__=='__main__':
    import sys; sys.path.insert(0,'work/tools')
    from bs import *
    for f in('SM1/SM04.BS','SM1/SM01.BS'):
        d=open('work/orig/d1/BS/'+f,'rb').read(); a=dec(d); b,q=enc(a,len(d)); c=dec(b); print(f,len(d),len(b),q,np.abs(np.asarray(a).astype(int)-np.asarray(c)).mean(),struct.unpack('<4H',b[:8]),struct.unpack('<4H',d[:8]))
