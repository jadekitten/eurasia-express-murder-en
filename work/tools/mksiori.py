from mkpg import *
FN='tahoma.ttf'; K=(25,25,25); BG=(246,247,229); RED=(143,0,20); GR=(110,110,110)
A=dict(font=FN,color=K)
def t(im,r,s,size=10.5,**k): text(im,r,s,size=size,**{**A,**k})
def new(): return Image.new('RGB',(288,176),BG)
def D(im): return ImageDraw.Draw(im)
def bar(im,h):
    d=D(im); d.rectangle((0,0,288,30),fill=BG); w=sum(cw(c,FN,12) for c in h); a=(288-w)/2-8
    d.rectangle((0,11,a,22),fill=RED); d.rectangle((288-a,11,288,22),fill=RED); t(im,(0,9,288,16),'^'+h,12)
def day(rows,memo=True,h=None):
    im=new(); d=D(im); y=10.5; Y=lambda: round(y); n=len(rows); top=Y()
    for r in rows:
        if isinstance(r,str): d.rectangle((9,Y(),280,Y()+12),fill=RED); text(im,(9,Y(),272,12),'^{w}'+r,font=FN,size=10,vc=True); y+=12; continue
        a,b,c=r; t(im,(9,Y(),40,12),'>'+a,10,vc=True)
        t(im,(56,Y(),36,12),'^'+b,9.5,vc=True); t(im,(99,Y(),180,12),c,10,vc=True,smin=7.5); y+=12
        d.line((9,Y(),280,Y()),fill=(185,185,175)); d.line((53,Y()-12,53,Y()),fill=GR); d.line((94,Y()-12,94,Y()),fill=GR)
    e=166 if memo else Y(); d.line((9,Y(),280,Y()),fill=GR); d.rectangle((9,top,280,e),outline=GR)
    if memo: t(im,(16,Y()+2,60,12),'memo',10)
    return im
M,Dp,Ar,Go='Meet','Dep.','Arr.','Leave'
def day_t(n): return f'Schedule (Day {n})'
def side(im,o,s,ys=((23,55),)):
    """replace vertical side labels"""
    c=o.getpixel((284,150)); d=D(im)
    for a,b in ys:
        d.rectangle((280,a,288,b),fill=c); W=Image.new('RGB',(60,9),c); text(W,(0,-.5,60,9),s,font=FN,size=7.5,color=K); im.paste(W.rotate(-90,expand=True).crop((1,0,9,60)),(280,a))
def head(im,o,s,y=0):
    c=o.getpixel((3,150)); d=D(im); big=Image.new('L',(37*4,37*4),0); ImageDraw.Draw(big).ellipse((0,0,29*4,29*4),fill=255)
    d.rectangle((19,y+5,279,y+22),fill=BG); m=big.resize((37,37),Image.BOX); im.paste(Image.new('RGB',(37,37),c),(19,y+6),m); d.line((28,y+23,288,y+23),fill=GR); t(im,(28,y+9,250,14),s,11.5)
def title(im,o,s):
    c=o.getpixel((3,150)); d=D(im); d.rectangle((60,0,235,32),fill=BG); S=Image.new('RGB',(88*4,22*4),BG); ImageDraw.Draw(S).ellipse((0,-22*4,87*4,21*4),fill=c); im.paste(S.resize((88,22),Image.BOX),(100,2)); text(im,(60,8,168,22),'^'+s,font='georgiab.ttf',size=17,color=K)
def er(im,*rs):
    for r in rs: D(im).rectangle(r,fill=BG)
def city(o,s,body,box=None,bh=None):
    im=o.copy(); er(im,(9,30,278,174)); title(im,o,s); t(im,(15,38,260,(134 if not box else bh-42)),body)
    if box: bx(im,bh,*box)
    return im
def bx(im,y,ti,b,h=57): D(im).rounded_rectangle((15,y,272,y+h),8,outline=GR); t(im,(22,y+3,244,h-3),'^~ '+ti+' ~\n'+b)
def sight(o,s,rect,body,lab,eras=None):
    im=o.copy(); er(im,eras or rect); head(im,o,s); x,y,x2,y2=eras or rect; t(im,(rect[0],rect[1],rect[2]-rect[0],rect[3]-rect[1]),body); side(im,o,lab); return im
def two(o,a,ab,b,bb,lab,y2,ys):
    im=o.copy(); er(im,(9,2,279,174)); head(im,o,a); t(im,(17,27,258,y2-24),ab); head(im,o,b,y2); t(im,(17,y2+27,258,174-y2-27),bb); side(im,o,lab,ys); return im
def rules(o,rows,letter=None,h=None):
    im=o.copy()
    return im
if __name__=='__main__':
    o=[dec(b) for b in arc(raw('SIORI1'))]; P={}
    im=o[0].copy(); c=im.getpixel((200,60)); d=D(im)
    for r in ((10,4,180,24),(128,66,262,92),(150,126,245,146)): d.rectangle(r,fill=c)
    t(im,(12,6,240,16),"Reimei Girls' Academy High School",13,font='georgiab.ttf'); t(im,(130,70,140,20),'School Trip Guide',15.5,font='georgia.ttf'); t(im,(120,130,140,14),'^Shanghai - London',12,font='georgia.ttf'); P[0]=im
    im=new(); bar(im,'Purpose of the School Trip'); t(im,(12,37,264,108),"The countries of Asia now stand at a great crossroads. As members of Asia ourselves, we too must think about \"what we should do\" and \"what we can do\" from now on.\nThis school trip will be a good opportunity to do so, and is sure to be a precious experience you will remember all your lives.\nNever forget that you are students of Reimei Girls' Academy, and reach out to as many people as you can. And please, find the future of Asia.")
    t(im,(12,150,264,16),'>{k}Yunosuke Usami, Chairman',12,font='segoesc.ttf'); P[1]=im
    def sec(im,l,s,y):
        d=D(im); w=sum(cw(ch,FN,11) for ch in s); d.rounded_rectangle((13,y,13+30+w,y+18),9,outline=K,fill=BG); d.rounded_rectangle((13,y,34,y+18),9,fill=RED); d.rectangle((26,y,34,y+18),fill=RED); text(im,(19,y+2,20,14),'{w}'+l+'.',font=FN,size=11); t(im,(38,y+2,200,14),s,11)
    def num(im,n,s,y,h):
        D(im).ellipse((33,y-2,49,y+14),outline=K); t(im,(33.5,y-.5,16,13),f'^{n}',10); t(im,(55,y,224,h),s)
    im=new(); bar(im,'Rules for the School Trip'); t(im,(12,34,264,42),"The school trip is an extension of classroom study and the biggest event at our school. Make sure of what you studied beforehand, and put your heart into learning."); sec(im,'A','Before the trip',85); num(im,1,'Tell your family the schedule and how to reach you.',114,14); num(im,2,'Take care of your health and be in good shape.',140,14); P[2]=im
    im=new(); num(im,3,'Check your things again the night before you leave.',20,14); t(im,(37,44,244,128),"a. Student handbook and writing materials\nb. Passport\nc. School Trip Guide\nd. Uniform (formal winter wear, with the regulation\n|13|ribbon and school badge)\ne. Your own clothes (for inside the hotel only)\nf. Health supplies and a copy of your insurance card\ng. Rain gear\nh. Spending money (up to 50,000 yen, including\n|13|fares and meals during free time)",smin=9); P[3]=im
    im=new(); sec(im,'B','Day of departure',18); num(im,1,'If you cannot come, be sure to call the school.\nCall between 6:00 and 6:30',47,28); num(im,2,'Meeting time and place\n6:30   Silver Bell, Tokyo Station',86,28); num(im,3,'At Narita Airport\n8:30   Int\'l group check-in counter\n9:40   Boarding gate, JAL to Shanghai',124,42); P[4]=im
    im=new(); sec(im,'C','During the trip',18); num(im,1,'Always be on time, and never trouble others.',47,14); num(im,2,'As a rule, bed check is at 21:30 and lights out at 22:00.',74,28); num(im,3,"In free time do not go off on your own; always stay with your group.\nIf there is any trouble, contact your homeroom teacher at once and follow instructions.",112,56); P[5]=im
    # overview table
    im=o[6].copy()
    S=lambda x:x/2.5
    L=[[('10:00','Leave Narita'),('12:00','Shanghai'),('14:00','Sightseeing'),('19:30','Hotel')],[('10:00','Board the'),('','Eurasia Express'),('18:00','Guangzhou Stn.'),('19:00','Hotel')],[('8:30','Sightseeing'),('19:30','Hotel')],[('11:30','Hong Kong'),('13:30','Island tour'),('19:00','Hotel')],[('10:30','Kai Tak Airport'),('15:30','Paris Airport'),('19:00','Hotel')]]
    Rr=[[('8:30','Sightseeing'),('20:00','Hotel')],[('8:30','Sightseeing'),('20:00','Hotel')],[('10:00','Board the'),('','Eurasia Express'),('16:00','London'),('18:00','Hotel')],[('8:30','Sightseeing'),('19:30','Hotel')],[('8:30','Sightseeing'),('19:45','Leave Heathrow')],[('15:20','Narita Airport')]]
    ly=[22,122,221,271,344]; 
    er(im,(51,9,143,166),(187,9,278,166))
    for X,G in ((52,L),(188,Rr)):
        i=0
        for g in G:
            for a,b in g: t(im,(X,9+i*9.93,24,10),'>'+a,8.5); t(im,(X+28,9+i*9.93,64,10),b,8.5,smin=6.5); i+=1
    lab=[(8,9,49,48,'Day 1','Japan-\nShanghai'),(8,49,49,88,'Day 2','Shanghai-\nGuangzhou'),(8,89,49,108,'Day 3','Guangzhou'),(8,109,49,137,'Day 4','Guangzhou-\nHong Kong'),(8,139,49,166,'Day 5','Hong Kong-\nParis'),(145,9,186,28,'Day 6','Paris'),(145,29,186,48,'Day 7','Paris'),(145,49,186,88,'Day 8','Paris-\nLondon'),(145,89,186,108,'Day 9','London'),(145,109,186,128,'Day 10','London-'),(145,129,186,166,'Day 11','Japan')]
    for x,y,x2,y2,a,b in lab:
        # rebuild two-colour cell from its corners
        ca=o[6].getpixel((x+3,y+3)); cb=o[6].getpixel((x2-2,y2-2)); w,h=x2-x+1,y2-y+1; C=Image.new('RGB',(w*4,h*4),cb)
        ImageDraw.Draw(C).polygon([(0,0),(w*4,0),(0,h*4)],fill=ca)
        im.paste(C.resize((w,h),Image.BOX),(x+1,y+1)); D(im).rectangle((x+1,y+1,x2,y2)) if 0 else None
        nb=b.count('\n')+1; t(im,(x+1,y,w,10),'^'+a,8.5); t(im,(x+1,y2-9*nb-(0 if h<22 else 0),w,9*nb),'^'+b.replace('\n','\n^'),7.6,smin=6)
    d=D(im)
    for x in (8,50,144,186,279): d.line((x,8,x,167),fill=GR)
    for y in (8,167): d.line((8,y,279,y),fill=GR)
    for y in (48,88,108,137): d.line((8,y,144,y),fill=GR)
    for y in (28,48,88,108,128): d.line((144,y,279,y),fill=GR)
    P[6]=im
    P[7]=day([day_t(1),('6:30',M,'Tokyo Station <Silver Bell>'),('7:00',Dp,'Narita Express'),('8:00',Ar,'Narita Airport'),('10:00',Dp,'JAL flight from Narita to Shanghai'),('12:00',Ar,'Shanghai (bus to hotel)'),('14:00',Go,'Sightseeing by bus'),('','','   <Yu Garden>'),('','','   <The Bund>'),('18:00','','   Dinner at <Xiao Shao Xing>'),('19:30',Ar,'Overnight at <Jin Jiang Hotel>')])
    P[8]=city(o[8],'Shanghai',"Continental climate, with hot summers and cold winters. The seasons are distinct, and it is fairly mild all year round, much like Tokyo or Osaka. Days and nights differ in temperature more than in Japan.\n\nThe official language is Mandarin, based on Beijing speech and understood all over the country. In everyday life people speak Shanghainese in central China, and Hokkien, Cantonese or Hakka in the south. (The characters are the same, but pronounced differently.)")
    im=o[9].copy(); er(im,(9,2,278,174)); t(im,(18,16,254,150),"The time difference from Japan is 1 hour. There are no time zones within China.\n\nBecause days and nights differ so much in temperature, colds and upset stomachs are the most common illnesses in China.\n\n(Do not drink the tap water. Your hotel provides hot water in a pot and drinking water.\nThe school will bring cold medicine, stomach medicine, painkillers and so on, but as the air is dry you may want to bring throat medicine or lozenges.)"); P[9]=im
    P[10]=sight(o[10],'<The Bund>',(142,30,276,172),"Once the site of the British-American settlement. Now it is a district of government offices and businesses, lined with stone and brick buildings from the settlement days, such as the Shanghai Customs House with its mosaic ceiling. The promenade along the Huangpu River is beautiful with its plane trees, and you can watch great liners and junks go by.",'Shanghai',(142,26,279,174))
    P[11]=two(o[11],'<Xiao Shao Xing>',"A chicken restaurant in the Dashijie food street. Its white-cut chicken - choice hens boiled whole and eaten with a soy-based sauce - is famous. There is always a long line.",'<Jin Jiang Hotel>',"Built in 1931 as luxury apartments in the French Concession. Four buildings stand on its vast 40,000 square meter grounds: the red-brick north building, the middle building with the Presidential Suite where Prime Minister Tanaka and President Nixon stayed, the new south building, and the west building with its shops.",'Shanghai',64,((23,60),(87,124)))
    sheet(put('SIORI1',P),'SIORI1')
    o=[dec(b) for b in arc(raw('SIORI2'))]; P={}
    P[0]=day([day_t(2),('8:00',M,'Hotel lobby'),('8:30',Dp,'Bus to Shanghai Station'),('10:00',Dp,'Eurasia Express'),('18:00',Ar,'Guangzhou Station (bus to hotel)'),('19:30',Ar,'Dinner at <Garden Hotel>')])
    P[1]=city(o[1],'Guangzhou',"Autumn (October-November) and spring (March-April) are the best seasons to visit. In winter cold fronts can make it as cold as Tokyo, but the coasts of Fujian and Guangdong stay fairly warm. Hainan Island is a rainy land of endless summer, with a climate like Hawaii's.",("Tipping: China","There is basically no custom of tipping in China (though foreign-owned hotels may accept tips). It is enough to say thank you in Chinese: \"xie xie\"."),100)
    P[2]=day([day_t(3),('8:00',M,'Hotel lobby'),('','','Sightseeing by bus'),('','',"<Guangdong Museum> <Lu Xun Memorial>"),('12:00',Ar,'Lunch at <Beiyuan Restaurant>'),('','','<Zhenhai Tower>'),('','','<Sun Yat-sen Memorial Hall>'),('','','<Temple of the Six Banyan Trees>'),('','','<Guangxiao Temple>'),('','','<Shamian Island>'),('18:00',Ar,'Dinner at <Guangzhou Restaurant>'),('19:30',Ar,'<Garden Hotel>')],memo=False)
    P[3]=sight(o[3],'<Sun Yat-sen Memorial Hall>',(17,30,139,172),"Built in 1931 to honor Sun Yat-sen. This eight-sided building in Chinese palace style is 50 meters high. Inside, an assembly hall for 5,000 people lies under a domed ceiling without a single pillar. In front stands a 5-meter statue of Sun Yat-sen.",'Guangzhou',(14,38,142,172))
    P[4]=day([day_t(4),('7:30',M,'Hotel lobby'),('8:00',Go,'Bus to Hong Kong'),('11:30',Ar,'Hong Kong'),('12:00','','Lunch at <Aberdeen>'),('13:00',Go,'Tour of Hong Kong Island by bus'),('','','<Repulse Bay>'),('','','<Aw Boon Haw Garden>'),('','','<Victoria Peak>'),('17:30',Ar,'Dinner at <Sea Palace>, then hotel')])
    P[5]=city(o[5],'Hong Kong',"Hong Kong is subtropical, but has four seasons like Japan. Autumn lasts from late September to early December, with temperatures around 20 degrees. It is the most pleasant season of the year.\n\n98 percent of its 6 million people are Chinese, and everyday speech is mostly Cantonese. As a former British territory it also uses English as an official language, and English is understood in public facilities, shops and most other places travelers visit.\n\nThe time difference from Japan is 1 hour, as in Shanghai and Guangzhou.")
    P[6]=sight(o[6],'<Victoria Peak>',(17,38,150,172),"The lookout commands Hong Kong's \"million-dollar night view\". With Victoria Harbour at its center, the forest of buildings is spread out before you. At night the bright neon glitters like jewels, and its dreamlike beauty is said to be the finest in the world.",'Hong Kong',(14,36,152,172))
    P[7]=day([day_t(5),('7:30',M,'Hotel lobby'),('8:00',Go,'Bus to Kai Tak Airport'),('10:30',Dp,'Air France to Paris'),('15:30',Ar,'Paris, Charles de Gaulle Airport'),('','','Bus to hotel'),('19:30','','Dinner at hotel restaurant')])
    P[8]=city(o[8],'France',"About 1.5 times the size of Japan and stretching out in all directions, this country has very different climates in the north and south, east and west. The flatlands around Paris get quite cold, averaging 2 to 3 degrees at the coldest time of winter. In midsummer the temperature rises to between 25 and 30 degrees during the day, but as the humidity is low the heat is bearable.")
    im=o[9].copy(); er(im,(9,2,278,174)); bx(im,18,"Tipping: France","A tip is really a way to show, with money, your gratitude for something a person has done for you. That is why there are no fixed rules.\nAbout 5 to 10 francs for a porter who carries your bags, and about 10 francs for a maid.",86); P[9]=im
    sheet(put('SIORI2',P),'SIORI2')
    o=[dec(b) for b in arc(raw('SIORI3'))]; P={}; F='France'
    P[0]=day([day_t(6),('8:00',M,'Hotel lobby'),('8:30',Go,'Sightseeing by bus'),('','','<Champ de Mars>'),('','','<Eiffel Tower> <Arc de Triomphe>'),('','','<Champs-Elysees>'),('12:00',Ar,'Lunch at <Laurent>'),('','','<Place de la Concorde>'),('','','<Musee de l\'Orangerie>'),('','','<The Louvre>'),('','','Dinner at <Gerard Besson>'),('20:00',Ar,'Hotel')],memo=False)
    P[1]=sight(o[1],'<Eiffel Tower>',(143,36,277,160),"The symbol of Paris, once the tallest structure in the world.\nBuilt in 1889 by the engineer Gustave Eiffel as a monument for the World's Fair.\nIt is famous for its graceful silhouette, beautiful against the park around it.",F,(141,34,279,172))
    P[2]=sight(o[2],'<Arc de Triomphe>',(17,36,150,172),"A magnificent arch in the middle of the round Place Charles de Gaulle-Etoile, at the end of the Champs-Elysees.\nOrdered by Napoleon I in 1806 to celebrate the glorious victories of the French army. It was completed 30 years later, in 1836.",F,(14,38,152,172))
    P[3]=two(o[3],'<Champs-Elysees>',"The avenue that joins the Etoile and the Place de la Concorde: 124 meters wide and about 1.9 km long. It is lined with horse chestnuts, whose fresh green is lovely in early summer.",'<Place de la Concorde>',"A magnificent square at the east end of the Champs-Elysees. It took 20 years from 1755 to build, to hold a statue of Louis XV on horseback, and was first called \"Place Louis XV\". It became \"Place de la Revolution\" during the French Revolution, and got its present name \"Concorde (harmony)\" in 1795.",F,64,((23,55),(87,119)))
    P[4]=sight(o[4],"<Musee de l'Orangerie>",(16,36,146,172),"A museum at the west end of the Tuileries Garden, which spreads out east of the Place de la Concorde. It is known for its Claude Monet rooms. The dreamlike colors of the \"Water Lilies\", covering whole walls, are wonderful.",F,(14,38,146,128))
    P[5]=sight(o[5],'<The Louvre>',(17,116,262,172),"A world-famous museum with an enormous collection. Its more than 200,000 exhibits are divided into 6 departments: paintings, sculptures, decorative arts, Egyptian, Oriental, and Greek and Roman.",F,(14,116,278,174))
    P[6]=day([day_t(7),('8:00',M,'Hotel lobby'),('8:30',Go,'Sightseeing by bus'),('','','<Place des Vosges>'),('','','<Musee Carnavalet>'),('','','<Musee Picasso>'),('12:00',Ar,'Lunch at <Fontecour>'),('','','<Saint-Roch Church> <The Opera>'),('','','<Saint-Pierre Church>'),('','','<Sacre-Coeur>'),('','','<Musee de Montmartre>'),('18:00',Ar,'Dinner at <Goumard>, then hotel')],memo=False)
    P[7]=sight(o[7],'<The Opera>',(17,30,144,172),"Facing the Avenue de l'Opera, it was designed by Charles Garnier, chosen from among 171 entrants, and is the largest in the world.\nBusts of composers such as Haydn and Bach adorn its front, and the splendor of its interior is astonishing.",F,(14,24,147,174))
    P[8]=sight(o[8],'<Sacre-Coeur>',(142,28,278,172),"Stands majestically on top of a hill 130 meters above sea level. The white building, brilliant against the blue sky, is in the Romano-Byzantine style.\nThe great central dome was built to help the people recover from the blows of the Franco-Prussian War of 1870 and the Paris Commune. It was completed in 1919.",F,(140,25,279,172))
    sheet(put('SIORI3',P),'SIORI3')
    o=[dec(b) for b in arc(raw('SIORI4'))]; P={}; F='Britain'
    P[0]=day([day_t(8),('7:00',M,'Hotel lobby'),('7:30',Go,'Bus to station in Paris'),('10:15',Dp,'Eurasia Express'),('16:00',Ar,'Station in London (bus to hotel)'),('18:30','','Dinner at hotel restaurant')])
    P[1]=city(o[1],'Britain',"Like Japan, Britain is a country long from north to south, but even London, in the south, lies farther north than Hokkaido. Still, thanks to a warm current called the Gulf Stream that flows around it, the cold is never unbearable.",("Tipping: Britain","The custom of tipping is said to be slowly fading in Britain. Hotel charges include a service charge, so there is no need to leave an extra tip."),97)
    P[2]=day([day_t(9),('8:00',M,'Hotel lobby'),('8:30',Go,'Sightseeing by bus'),('','','<Westminster Bridge>'),('','','<Houses of Parliament> (Big Ben)'),('','','<Westminster Abbey>'),('','','<Admiralty Arch>'),('','','<Buckingham Palace>'),('12:00',Ar,"Lunch at <Walton's>"),('','','<Albert Memorial>'),('','','<Natural History Museum> <Science Museum>'),('18:00',Ar,'Dinner at <Chandos>, then hotel')],memo=False)
    P[3]=sight(o[3],'<Houses of Parliament>',(17,38,146,172),"A splendid Gothic building facing the Thames, east of Westminster Abbey. It was originally built as a palace, and was used as the royal residence until around the 16th century.\nOn its north side stands the famous clock tower, Big Ben.",F,(14,36,146,172))
    P[4]=sight(o[4],'<Admiralty Arch>',(16,36,148,172),"A grand triumphal arch at the entrance to The Mall, the beautiful tree-lined road from Trafalgar Square to Buckingham Palace.\nBuilt in 1910 in memory of Queen Victoria, it is famous for its beautiful curve. Of its three gates, the central one is for royalty only and is usually closed.",F,(14,38,150,174))
    P[5]=sight(o[5],'<Buckingham Palace>',(17,113,262,172),"The home of Britain's monarchs ever since Queen Victoria moved in, in the middle of the 19th century. Surrounded by black iron railings, it looks surprisingly plain and simple. When the Queen is in the palace, a flag flies on the roof at the front.",F,(14,112,278,174))
    P[6]=day([day_t(10),('8:00',M,'Hotel lobby'),('8:30',Go,'Sightseeing by bus'),('','','<Tower Bridge> <Tower of London>'),('','','<Trafalgar Square>'),('11:30',Ar,'Lunch at <Rules>'),('13:00','','<British Museum>'),('16:30',Dp,'Bus to Heathrow Airport'),('19:45',Dp,'JAL to Narita, Japan'),day_t(11),('15:20',Ar,'Narita Airport'),('17:13',Dp,'Narita Express'),('18:30','','End of trip, Tokyo Stn. <Silver Bell>')],memo=False)
    P[7]=sight(o[7],'<Tower Bridge>',(17,38,148,140),"The most magnificent of the bridges over the Thames. A fixed structure about 270 meters long, it has two Gothic towers in the middle, left and right.\nBuilt in 1894, in the heyday of the British Empire.",F,(14,38,146,140))
    P[8]=sight(o[8],'<Tower of London>',(16,37,146,174),"Built as a palace in 1078 by William, Duke of Normandy, and added to by one king after another. Around the White Tower, now a museum, are a prison, an observatory, an armory and more. It is known as the stage of past tragedies, with its many imprisonments and executions.",F,(14,38,147,174))
    P[9]=sight(o[9],'<British Museum>',(17,40,258,172),"Said to be the greatest museum in the world for the history of human culture. It opened in 1759 with the 80,000 items collected by the physician Hans Sloane, together with the old books of Robert Harley and others. Since then the exhibits gathered from around the world and the cultural treasures brought from every part of the British Empire have grown to an immense number. They are now displayed in separate sections: museum, art gallery, library, ethnographic museum and so on.",F,(14,38,278,174))
    im=new(); f='georgiai.ttf'; t(im,(0,5,288,18),"^School Song of Reimei Girls' Academy",13,font='georgiab.ttf'); t(im,(0,21,288,10),'^Words: Mikkao Mutsuki   Music: Kunihito Anmi',8.5,font='georgia.ttf')
    for i,v in enumerate(("1. Born into a brand new age,\n   We cherish virtue and grace;\n   In sparkling streams we are made pure.\n   With dignity, ring the bells of joy!\n   Reimei, Reimei, evermore!","2. Raised amid the bounteous green,\n   We honor manners and restraint,\n   Clad in a dazzling, sacred light.\n   With pride, ring the bells of blessing!\n   Reimei, Reimei, evermore!","3. Truth's bright radiance in our hearts,\n   We march ahead along our way,\n   With spirits free, spreading peace.\n   With kindness, ring the bells of fortune!\n   Reimei, Reimei, evermore!")): t(im,(62,34+i*47,220,47),v.replace('\n   ','\n|11|'),9.3,font=f,lead=1.0,smin=8)
    P[10]=im
    sheet(put('SIORI4',P),'SIORI4')
