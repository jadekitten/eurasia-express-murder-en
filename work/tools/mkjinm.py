from mkpg import *; from jinm import *
o=[dec(b) for b in arc(raw('JINM'))]; BG=dec(arc(raw('JINMBG'))[0]); I={}
im=o[0].copy(); im.paste(BG.crop((146,0,288,176)),(146,0)); text(im,(156,22,124,140),J0,size=12); I[0]=im
for n,p in J.items():
    im=BG.copy()
    text(im,(6,8,130,20),'^'+p['name'],size=14,bold=1); text(im,(8,36,126,96),p['left'],size=11.5,lead=1.45)
    if p['extra']: text(im,(8,128,128,40),p['extra'],size=11)
    text(im,(154,10,130,160),p['right'],size=11.5)
    if n==9: b=(238,130,286,172); im.paste(o[9].crop(b),b[:2])
    I[n]=im
sheet(put('JINM',I),'JINM')
