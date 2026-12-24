"""text/roll.txt -> build/SR.TXT (line count and blank lines as in the original)"""
import sys; sys.path.insert(0,'work/tools')
import build as B
W=B.W; o=open(W+'orig/d3/SR.TXT','rb').read(); L=o.split(b'\r\n'); T=[l.rstrip('\n') for l in open(W+'text/roll.txt',encoding='utf8') if l.strip()]
X0=17   # the picture area starts here
def at(x,t):
    assert X0<=x and x+B.width(t)<=288,(t,x,B.width(t)); n=min(x,253)+1
    while n in(13,10,32): n+=1
    return bytes([2,n])+B.enc(t).encode('latin1').replace(b' ',b'\xa0')
out=[]; E=[i for i,l in enumerate(L) if l==b'END'][0]; n=0
for i,l in enumerate(L):
    if i>=E or not l.replace(b'\x9a\x98',b'').strip(): out.append(l if i>=E else b''); continue
    t=T[n]; n+=1
    if t[0]=='^': t=t[1:]; b=at(160-B.width(t)//2,t)
    elif ';' in t: a,c=t.split(';'); b=at(150-B.width(a),a)+(at(166,c) if c else b'')
    else:
        a,c=t.split('|'); g=128; g=max(g,B.width(a)+X0); g=min(g,278-B.width(c)); b=b''
        if a: b=at(g-B.width(a),a)
        b+=at(g+10,c)
    assert len(b)<=62 and len(b)>0,(t,len(b)); out.append(b)
assert n==len(T),(n,len(T)); d=b'\r\n'.join(out); print(len(d),len(o),n); assert len(d)<=len(o)
open(W+'build/SR.TXT','wb').write(d+bytes(len(o)-len(d)))
