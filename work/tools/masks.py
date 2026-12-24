import struct
d=open('work/orig/d1/SLPM_861.35','rb').read()[0x800:]; o=lambda a:a-0x80010000
cnt=d[o(0x80088308):o(0x80088334)]
ent=[struct.unpack_from('<5h',d,o(0x80088334)+i*10) for i in range(185)]
def pages():
    k=0; r=[]
    for c in cnt: r.append(list(range(k,k+c))); k+=c
    return r
