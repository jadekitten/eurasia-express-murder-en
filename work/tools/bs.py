"""Container (TMS/BSS/BSI) reader and BS (MDEC still) decoder through ffmpeg."""
import struct,subprocess,io,numpy as np
from PIL import Image
def arc(d):
    n=struct.unpack_from('<I',d)[0]; o=struct.unpack_from(f'<{n}I',d,4); b=4+4*n; o=list(o)+[len(d)-b]
    return [d[b+o[i]:b+o[i+1]] for i in range(n)]
def wrap(bs,w,h,fr=1):
    out=b''; n=max(1,(len(bs)+2015)//2016)
    for i in range(n):
        c=bs[i*2016:(i+1)*2016].ljust(2016,b'\0')
        hd=struct.pack('<IHHIIHH',0x80010160,i,n,fr,len(bs),w,h)+bs[:8]+b'\0'*4
        out+=b'\0'+b'\xff'*10+b'\0'+b'\0\2\0\2'+bytes([1,1,0x48,0]*2)+hd+c+b'\0'*280
    return out
def dec(bs,w=288,h=176):
    w2,h2=(w+15)//16*16,(h+15)//16*16
    r=subprocess.run(['ffmpeg','-v','error','-f','psxstr','-i','-','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],input=wrap(bs,w2,h2)*2,capture_output=True)
    if len(r.stdout)<w2*h2*3: return None
    return Image.frombytes('RGB',(w2,h2),r.stdout[:w2*h2*3])
