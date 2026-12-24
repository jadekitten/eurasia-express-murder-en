from mkpg import *
import numpy as np,cv2
FN='tahoma.ttf'; HW='comic.ttf'; K=(25,25,25)
def inp(im,rects,thr=26,dil=2,rad=4,keep=()):
    a=np.array(im.convert('RGB')); g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(int); bg=cv2.medianBlur(g.astype('u1'),31).astype(int)
    m=((bg-g)>thr).astype('u1'); z=np.zeros_like(m)
    for x,y,x2,y2 in rects: z[y:y2,x:x2]=1
    for x,y,x2,y2 in keep: z[y:y2,x:x2]=0
    m=cv2.dilate(m*z,np.ones((2*dil+1,)*2,'u1'))*z; return Image.fromarray(cv2.inpaint(a,m*255,rad,cv2.INPAINT_TELEA))
def flat(im,rects):
    im=im.copy(); a=np.array(im).astype(int)
    for r in rects:
        x,y,x2,y2=r; q=a[y:y2,x:x2].reshape(-1,3); q=q[q.sum(1)>=np.percentile(q.sum(1),60)]; ImageDraw.Draw(im).rectangle((x,y,x2-1,y2-1),fill=tuple(int(v) for v in np.median(q,0)))
    return im
def t(im,r,s,size=10.5,font=FN,color=K,**k): text(im,r,s,size=size,font=font,color=color,**k)
D=ImageDraw.Draw
def logo(im,big,small,box=(178,14)):
    """replace the Japanese on the title logo. big/small = rects to refill"""
    a=np.array(im.convert('RGB')).astype(float); rng=np.random.default_rng(1)
    ref=np.array([198,96,62.])
    for x,y,x2,y2 in (big,small):
        reg=a[y:y2,x:x2]; f=reg[(abs(reg-ref).sum(-1)<70)]; mu=f.mean(0) if len(f)>20 else ref
        n=cv2.GaussianBlur(rng.normal(0,1,(y2-y,x2-x)).astype('f4'),(0,0),.7); n=n/n.std()*9
        a[y:y2,x:x2]=mu+n[...,None]
    im=Image.fromarray(a.clip(0,255).astype('u1'))
    def big_text(im,r,s,font,fill,sh):
        x,y,x2,y2=r; f=ImageFont.truetype(WF+font,200); b=f.getbbox(s); T=Image.new('L',(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(T).text((-b[0],-b[1]),s,font=f,fill=255); T=T.resize((x2-x,y2-y),Image.LANCZOS)
        im.paste(Image.new('RGB',T.size,sh),(x+1,y+1),T); im.paste(Image.new('RGB',T.size,fill),(x,y),T)
    x,y,x2,y2=big; big_text(im,(x+3,y+5,x2-3,y2-4),'EURASIA EXPRESS','ariblk.ttf',(250,250,250),(70,20,15))
    x,y,x2,y2=small; big_text(im,(x+4,y+3,x2-4,y2-3),'MURDER','ariblk.ttf',(250,215,30),(70,20,15)); return im
if __name__=='__main__':
    # brochure
    o=[dec(b) for b in arc(raw('PASS'))]; P={}
    im=o[0].copy(); c=im.getpixel((275,165)); d=D(im); d.polygon([(224,168),(278,130),(287,132),(287,152),(256,175),(224,175)],fill=c)
    w_=0; WI=Image.new('L',(90*4,16*4),0); f=F('arialbd.ttf',44); w=f.getlength('ENGLISH'); ImageDraw.Draw(WI).text((180-w/2,2),'ENGLISH',font=f,fill=255); WI=WI.rotate(32.5,expand=True,resample=Image.BICUBIC); WI=WI.resize((WI.width//4,WI.height//4),Image.BOX); im.paste(Image.new('RGB',WI.size,(240,250,250)),(261-WI.width//2,154-WI.height//2),WI); P[0]=im
    def pg(i,rects,*tx,**k):
        im=inp(o[i],rects,**k); 
        for r,s,z in tx: t(im,r,s,z)
        return im
    IN=(9,10,276,164)
    def cap(im,L,s,x=16,y=13,bx=None):
        d=D(im); bx=bx or (14,14,36,36); d.rectangle(bx,fill=(8,8,8)); t(im,(bx[0],bx[1]+1,bx[2]-bx[0]+1,22),'^'+L,18,color=(255,255,255),font='arialbd.ttf'); t(im,(bx[2]+3,bx[1]+7,240,16),s,13.5,font='arialbd.ttf')
    P[2]=pg(2,[(52,30,236,42),(10,54,279,164)],((50,29,188,14),'^Welcome to the Eurasia Express!',12),((14,57,262,106),"In 1980, amid the unification of the EU and the reforms in Eastern Europe, Eurasia Railways was launched as a joint project led by three countries: Britain, and France and China, who answered Britain's call.\nThe grand plan of linking Britain and China by rail met with far more difficulties than anyone expected, but ten years later, in 1990, it finally bore fruit when the London-Shanghai line opened.",11))
    P[3]=pg(3,[(10,80,279,164)],((14,82,262,80),"We now plan to raise the speed of the Eurasia Express still further and to extend its routes, and we are developing an advanced new train able to handle curves and steep slopes.\nAs a joint work by top designers from Britain, France and China, its design is drawing keen attention from railway people all over the world.",11))
    im=inp(o[4],[(12,12,165,36),(10,56,166,162)]); D(im).rectangle((14,12,40,38),fill=im.getpixel((60,46))); cap(im,'T','rademark',bx=(16,13,38,35)); t(im,(14,55,152,106),"An owl resting its wings on the branch of a tree: this is the symbol of our train.\nWe hope that every passenger who travels with us will enjoy a calm and restful journey. Our trademark expresses that wish.",11); P[4]=im
    im=inp(o[5],[(12,12,279,164)]); cap(im,'C','ar Attendant Service',bx=(12,13,34,35)); t(im,(13,42,264,120),"Every car of this train has its own car attendant.\nThey will help you move your luggage, show you to your seat, explain the facilities, and take orders for light meals and drinks, doing all they can to keep your journey pleasant.\nOne hour before departure they prepare the seats and compartments, set out route guides, and await your arrival. Please feel free to ask them for anything.",11); P[5]=im
    im=inp(o[6],[(12,12,279,160)]); cap(im,'T','he Cars',bx=(14,14,36,36))
    for i,(a,b) in enumerate((('Car 1','Lounge car, compartments (6)'),('Cars 2-8','Compartments (10 per car)'),('Car 9','Dining car (18 tables)'),('Cars 10-16','Standard cars (92 seats)'))): t(im,(12,45+i*13,62,13),'>'+a,11); t(im,(84,45+i*13,190,13),b,11)
    t(im,(12,108,264,52),"Please note that cars 1 to 8 are reserved for a private party today. As many of our passengers are from Japan, announcements will be made in Japanese first.",11); P[6]=im
    im=inp(o[7],[(12,12,279,160)]); cap(im,'Y','our Luggage',bx=(14,14,36,36)); t(im,(13,42,264,120),"Each car has a trunk rack; please use it for large luggage.\nIf the rack is full, please speak to an attendant. Kindly do not leave luggage in the corridor, as it is in the way of other passengers.\nWhether in your compartment or on the trunk rack, always lock your suitcases, and please keep your valuables with you at all times.",11); P[7]=im
    im=inp(o[8],[(12,12,279,160)]); cap(im,'E','urasia Railways Guide',bx=(14,14,36,36)); t(im,(13,46,264,116),"With the special Eurasia Rail Pass you can change from the Eurasia Express to other lines without the bother of paying extra.\n\nYou can also send your luggage ahead to any station covered by the Eurasia Rail Pass. This is very handy if you want to break your journey for a night or two of sightseeing.",11); P[8]=im
    im=inp(o[9],[(12,12,279,160)]); t(im,(13,16,264,146),"After arrival your luggage is kept at the station free of charge for 3 days. After that, please note that there is a storage fee for each day.\n\nIn some countries all luggage offices close on weekends and holidays, so please check the date and time of arrival when sending.\n\nLast year we also began a group service. (The group fare includes drinks.) For details, please ask at the ticket counter.",11); P[9]=im
    im=inp(o[10],[(12,12,279,72),(12,106,279,160)]); t(im,(13,15,264,52),"At some stops there may be passport and customs checks, which are unfamiliar to people from Japan. They are soon over, so do not worry. Don't be nervous; just think of it as a kind of ceremony.",11); t(im,(13,110,264,40),"Our railway guide is now available in pamphlets for passengers from more than 50 countries all over the world.",11); P[10]=im
    sheet(put('PASS',P),'PASS')
    # medical report
    o=[dec(b) for b in arc(raw('SIBOU'))]; P={}
    im=inp(o[0],[(10,16,280,165)],thr=12); t(im,(20,24,60,14),'Examined:',9.5); t(im,(68,22,120,16),'10/2/1998  10:42 AM',11,font=HW); t(im,(186,24,40,14),'Place:',9.5); t(im,(216,22,66,16),'Room 106',11,font=HW); t(im,(0,74,288,28),'^Medical Report',21,font='georgia.ttf'); t(im,(130,144,70,14),'Prepared by:',9.5); t(im,(192,140,90,18),'Kaoru Ibuki',13,font='segoesc.ttf'); P[0]=im
    im=flat(o[1],[(19,10,120,22),(89,22,274,84),(80,84,274,166)]); t(im,(21,11,140,13),"[ Condition of the victim ]" if 0 else "Condition of the victim:",9.5,font='tahomabd.ttf'); D(im).rectangle((17,9,271,167),outline=(70,70,70)); D(im).rectangle((272,8,275,168),fill=im.getpixel((280,60)))
    t(im,(92,23,178,56),"A. A stab wound 3 cm long and 0.5 cm wide in the left chest.\nB. An untanned, ring-shaped mark on the ring finger of the right hand.",10.5,font=HW); t(im,(84,82,185,84),"The victim died sitting in his seat. There is a stab wound from a sharp blade in the left chest, which is believed to have caused his death. From the external findings on the body and the state of the scene, it is thought to be murder.",10.5,font=HW); P[1]=im
    im=flat(o[2],[(17,9,272,167)]); d=D(im); g=(70,70,70); d.rectangle((17,9,271,167),outline=g); d.line((17,24,271,24),fill=g); d.line((17,39,271,39),fill=g); d.line((131,9,131,24),fill=g); d.line((185,24,185,39),fill=g); B='tahoma.ttf'
    t(im,(21,11,30,12),'Name:',9.5); t(im,(50,9.5,80,14),'Keisuke Usami',10.5,font=HW); t(im,(135,11,30,12),'Born:',9.5); t(im,(162,9.5,106,14),'April 8, 1970',10.5,font=HW)
    t(im,(21,27,164,12),'Height: 172 cm   Weight: 62 kg   Type AB',9.3,smin=7); t(im,(188,27,24,12),'Job:',9.5); t(im,(209,25.5,62,14),'HS teacher',10.5,font=HW)
    t(im,(21,41,150,12),'State when examined:',9.5,font='tahomabd.ttf'); t(im,(21,53,248,112),"When the student Sanae Doihara went into Room 106 to get her camera, she found the victim, Keisuke Usami, bleeding from the chest. He was already dead.\nThere were no signs of a struggle in the room, and nothing like a weapon was found there.\nThe victim's own room was Room 101. Why he died in Room 106 is unknown.",11,font=HW); P[2]=im
    sheet(put('SIBOU',P),'SIBOU')
    o=[dec(b) for b in arc(raw('LETTER'))]; im=o[0].copy(); D(im).rectangle((14,12,274,164),fill=im.getpixel((150,40))); t(im,(28,20,234,140),"Dear Tsubasa,\n\nI hear you're helping a private detective.\nThe truth is, something may happen on this trip that puts someone's life in danger.\nSo that nothing sad happens, please call the detective here right away.",12.5,font=HW,lead=1.35); sheet(put('LETTER',{0:im}),'LETTER')
    # endings
    b=arc(raw('EDLOGO')); P={}
    P[0]=logo(dec(b[0],320,240),(70,82,242,113),(129,122,197,139))
    S='>- Tsubasa Kataoka'; HI='Hello.'
    L={2:((30,17,226,112),HI+"\nBecause you treated an innocent person as the killer, I can hardly hold my head up right now.\nMs. Yoshikawa fell ill after that and is in the hospital, and the mood in our class is awful.\nThere's no undoing it now, but you've let me down.\nI don't think we'll ever meet again.\n"+S,(26,130,238,34),"P.S. I'll be billing you for my part-time wages by the day, so be ready!!!!"),
    3:((26,14,240,106),HI+"\nTo be blunt, I've had it with how hopeless you are.\nEven I could tell that wasn't the killer...\nEver since the case, Dr. Ibuki and my friends have all been oddly cold to me. I can't stay at this school like this. Aaaargh! You idiot! Idiot!!\nWe won't be meeting again.\n"+S,(24,122,240,30),"P.S. Idiot!!! Quit being a detective!!"),
    4:((30,16,232,112),HI+"\nThe way you question people is simply dreadful. Making every single one of them angry... I can't believe it, honestly.\nI think your problem isn't being a detective, it's being a {u}human{u}.\nI feel pathetic for ever believing in you. I'm so disappointed.\n"+S,(34,132,230,30),"P.S. Please pay your own fare to Shanghai, okay?"),
    5:((32,18,238,110),HI+"\nAren't you missing a few things a detective needs, like insight and powers of observation?\nWe never even found out who the killer was... Asking you was a huge mistake.\nMr. Nishikura keeps needling me and everybody's cold to me. I'm SO fed up!!\nGo find another job, you hack detective!!!\n"+S,(40,130,228,34),"P.S. You idiot! I'm quitting my job at the detective agency!!!"),
    6:((28,8,236,128),HI+"\nIdiot! Idiot! Idiot! Idiot!! Idiot! Idiot! Idiot!! Idiot! Idiot. Idiot!! Idiot. Idiot! Idiot! Idiot!! Idiot. Idiot! Idiot! Idiot!! Idiot!!! Idiot! Idiot! Idiot. Idiot!! Idiot! Idiot! Idiot!! Idiot. Idiot. Idiot! Idiot. Idiot!! Idiot. Idiot!\n"+S,(34,138,230,30),"P.S. You hack detective!! I hate you!!"),
    7:((32,18,232,100),HI+"\nI've talked it over with Reiko, and decided to leave the agency.\nYou know the reason {u}better than anyone{u}, so I won't bother to write it.\nIt was a short time, but thank you for everything.\n"+S,(40,120,226,34),"P.S. Reiko says she's quitting too. Ask her for the details."),
    8:((30,28,234,92),HI+"\nKosuke Kindaichi, Kogoro Akechi, Sherlock Holmes, Hercule Poirot... I guess great detectives can only live in novels after all. (I knew that, but still...)\nDo your best so that one day people call you a great detective too. I'll be quietly cheering for you.\n"+S,(26,130,238,34),"P.S. About my job at the agency: I'm quitting."),
    9:((32,8,240,122),HI+"\nI can't tell you how many times I've sighed since then... I regret ever asking you.\nWhat happened to those \"little gray cells\"? Huh? Hey!!\nAnd I thought you were a great detective...\nI can't face anyone since the case. I'm so mad! And I believed in you!!\nI'm quitting my job at the agency!!\n"+S,(36,134,234,32),"P.S. If you see me in town, don't talk to me!! I hate you!"),
    10:((24,14,240,102),HI+"\nYou turned out to be far more hopeless than I ever imagined.\nI guess I was wrong to think you were a great detective. It makes me laugh, really. It's so pathetic I could cry.\nFrom now on, please read the situation before you act.\n"+S,(18,120,240,30),"P.S. Take care of yourself. Goodbye...")}
    for n,(r1,a,r2,ps) in L.items():
        im=dec(b[n]); im=inp(im,[(12,6,276,170)],thr=26 if n!=6 else 45); t(im,r1,a,12,font=HW,smin=8.5); t(im,r2,ps,12,font=HW,smin=8.5); P[n]=im
    im=dec(b[11]); D(im).rectangle((60,60,240,120),fill=im.getpixel((20,20))); t(im,(0,76,288,26),'^A few days later...',19,font='georgia.ttf',color=(230,230,230)); P[11]=im
    s=put('EDLOGO',P); s[0][2].resize((1280,960),1).save(W+'shots/n_logo.png'); sheet(s[1:],'EDLOGO')
    b=arc(raw('OPLOGO')); im=dec(b[3],320,240); D(im).rectangle((0,0,320,240),fill=(0,0,0)); t(im,(20,74,280,110),"^This game is a work of fiction.\n^All characters, organizations and\n^names appearing in it are fictitious.",15,font='georgia.ttf',color=(235,235,235),lead=2); s=put('OPLOGO',{3:im}); s[0][2].resize((960,720),1).save(W+'shots/n_op.png')
