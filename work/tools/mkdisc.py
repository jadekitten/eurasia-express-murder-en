"""mkdisc.py [1 2 3 4]: copy original discs -> English/*.bin with every build/ file written in place (EDC/ECC redone); originals only read"""
import sys,os,shutil,hashlib,numpy as np; sys.path.insert(0,'work/tools'); sys.path.append('work/tools')
from iso import Disc
from disc import fix
from concurrent.futures import ThreadPoolExecutor
G=''; W=G+'work/'; O=G+'English/'; os.makedirs(O,exist_ok=True)
def make(i):
    src=G+f'Eurasia Express Satsujin Jiken (Japan) (Disc {i}).bin'; n=f'Eurasia Express Murder (English) (Disc {i})'; dst=O+n+'.bin'
    if not os.path.exists(dst) or os.path.getsize(dst)!=os.path.getsize(src): shutil.copyfile(src,dst)
    a=np.memmap(src,'u1','r').reshape(-1,2352); b=np.memmap(dst,'u1','r+').reshape(-1,2352); log=[]; ch=0; used=set()
    for p,l,z,fl,_ in Disc(src).walk():
        if fl&2: continue
        c=None; bn=p.split('/')[-1]
        for q in ('build/'+p,'build/SM/'+bn if '/SM' in p else None,'build/exe.bin' if p.startswith('SLPM_861') else None):
            if q and os.path.isfile(W+q): c=W+q; break
        if not c: continue
        used.add(c); d=open(c,'rb').read(); assert len(d)==z,(p,len(d),z); k=(z+2047)//2048
        s=np.array(a[l:l+k]); assert not (s[:,18]&0x20).any(),p
        chk=s.copy(); fix(chk); assert (chk==s).all(),('edc',p)
        s[:,24:2072]=np.frombuffer(d.ljust(k*2048,b'\0'),'u1').reshape(k,2048); fix(s)
        if (b[l:l+k]!=s).any(): b[l:l+k]=s
        ch+=k; log.append(p)
    b.flush(); cue=open(src[:-3]+'cue').read(); 
    import re; open(O+n+'.cue','w').write(re.sub(r'FILE ".*?"',f'FILE "{n}.bin"',cue))
    # everything outside the replaced files must equal the original
    diff=0 if os.environ.get('FULL') else 'not compared'
    for x in range(0,len(a),20000) if os.environ.get('FULL') else (): diff+=int((a[x:x+20000]!=b[x:x+20000]).any(1).sum())
    return i,len(log),ch,diff,used
if __name__=='__main__':
    D=[int(x) for x in sys.argv[1:]] or [1,2,3,4]; U=set()
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(make,D): print('disc',r[0],'files',r[1],'sectors',r[2],'changed sectors',r[3]); U|=r[4]
    A={os.path.join(r,f).replace('\\','/') for r,_,fs in os.walk(W+'build') for f in fs}; print('build files not used:',sorted(x[len(W):] for x in A-U))
    open(O+'Eurasia Express Murder (English).m3u','w').write(''.join(f'Eurasia Express Murder (English) (Disc {i}).cue\n' for i in range(1,5)))
