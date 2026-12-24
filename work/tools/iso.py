"""ISO9660 listing for MODE2/2352 images: python iso.py image -> lines: lba size mode name"""
import sys,struct
class Disc:
    def __init__(s,p,mode='rb'): s.f=open(p,mode)
    def raw(s,l,n=1): s.f.seek(l*2352); return s.f.read(2352*n)
    def data(s,l,size):
        o=bytearray()
        while len(o)<size:
            o+=s.raw(l)[24:24+2048]; l+=1
        return bytes(o[:size])
    def walk(s,lba=None,size=None,path=''):
        if lba is None:
            p=s.data(16,2048); lba,=struct.unpack_from('<I',p,158); size,=struct.unpack_from('<I',p,166)
        d=s.data(lba,size); i=0
        while i<len(d):
            n=d[i]
            if n==0: i=(i//2048+1)*2048; continue
            l,=struct.unpack_from('<I',d,i+2); z,=struct.unpack_from('<I',d,i+10); fl=d[i+25]; nl=d[i+32]; nm=d[i+33:i+33+nl]
            su=i+33+nl+(1-nl%2); attr=struct.unpack_from('>H',d,su+4)[0] if su+6<=i+n else 0
            if nm not in(b'\0',b'\1'):
                nm=nm.decode('latin1').split(';')[0]
                yield path+nm,l,z,fl,attr
                if fl&2: yield from s.walk(l,z,path+nm+'/')
            i+=n
if __name__=='__main__':
    d=Disc(sys.argv[1])
    for n,l,z,fl,a in d.walk(): print(f'{l:7} {z:10} {a:04x} {n}')
