from mkpg import *
R3=arc(raw('RIREKI3')); FN='tahoma.ttf'; BGC=(247,247,247); K=(20,20,20)
H="Reimei Girls' Academy"
G=[('1988',f"Graduated from Reimei kindergarten"),('1994',"Graduated from Reimei elementary"),('1997',"Graduated from Reimei junior high"),('',"Entered Reimei high school")]
C={
1:("Kaoru Ibuki","Jan. 22, 1967 (31)  Aquarius","Ichihara, Chiba","AB",[('1986',"Entered Reimei Medical University on 2nd try"),('1992',"After graduating, joined its hospital as a researcher"),('1993',f"Appointed physician at {H}")],"Got her driver's license in 1990.\nBecame physician at the Academy on the recommendation of her university mentor, Professor Okajima."),
2:("Keisuke Usami","Apr. 8, 1970 (28)  Aries","Fujisawa, Kanagawa","AB",[('1993',"Graduated from Kanagawa Univ. of Physical Education, Human Sciences"),('',f"P.E. teacher at {H}"),('1995',"Studied at Beijing Hongkou Univ. of P.E."),('1997',"Returned to the Academy")],"Great-grandmother founded the school; uncle is the current principal; father is in the Upper House.\n8th in 1992 Kanagawa intercollegiate tennis.\nRuns the tennis and ski clubs."),
3:("Tsubasa Kataoka","Sep. 25, 1981 (17)  Libra","Musashino, Tokyo","O",[('1994',"Graduated from Gotenyama South Elementary"),('1997',"Graduated from Shikenji Junior High; entered Takaoka Academy, girls' division"),('1998',"Transferred to Reimei high school")],"Went to ballet school from age 6 to 15.\nIn September 1998 moved to Yokohama with her parents because of her father's job."),
4:("Haruka Sano","June 30, 1981 (17)  Cancer","Kawasaki, Kanagawa","B",[('1988',"Graduated from Kizuki Kindergarten"),('1994',"Graduated from Higashi-Kizuki 2nd Elementary"),('1997',"Graduated from Akatsu Junior High"),G[3]],"Mother, Mizuki Sano, died of heart failure in November 1993.\nMember of the basketball club.\nFather is president of a software company."),
5:("Kyoko Tamiya","July 27, 1981 (17)  Leo","Setagaya, Tokyo","A",G,"Captain of the basketball club.\nHas played the violin since age 3.\n'94: brother Eisuke (8) killed in a traffic accident.\n'95: won the Kanto Violin Competition."),
6:("Sayo Chikamachi","Sep. 10, 1977            Virgo","Taito, Tokyo","A",[('1988',"Moved to Kanagawa after her parents' divorce"),('1993',"Graduated from Shimosawa 2nd Junior High"),G[3],('1994',"Died (aged 16)")],"Parents divorced in 1988.\n(Raised by her mother, Yoshie)\nCommitted suicide in 1994."),
7:("Sanae Doihara","Aug. 19, 1981 (17)  Leo","Setagaya, Tokyo","O",G,"Won the junior high English recitation contest.\nTook up scuba diving during summer vacation last year.\nFather is a Finance Ministry official."),
8:("Koichi Nishikura","Apr. 16, 1967 (31)  Aries","Matsumoto, Nagano","B",[('1980',"Graduated from Kitaguri Elementary"),('1983',"Graduated from Shimoshin Junior High"),('1986',"Graduated from Kikyogahara High School"),('1990',"Graduated from Hashida National University")],"1996: chemistry teacher at the Academy.\nBronze prize, children's mystery-writing contest.\nLoves the novels of Raymond Chandler. 3rd dan in calligraphy. Father is on the board of education."),
9:("Amiko Hongo","June 18, 1981 (17)  Gemini","Yokohama, Kanagawa","AB",G,"Has studied Japanese dance since age 3.\nIn 6th grade lost the grandmother she was close to.\nFather is a Yokohama city councilor."),
10:("Ryohei Mabuchi","Oct. 29, 1948 (49)  Scorpio","Shizuoka, Shizuoka","A",[('1971',"Joined Japanese National Railways"),('1975',"Married Yoshie Chikamachi"),('1993',"Joined Eurasia Railways, Japan branch"),('1995',"Cabin attendant, Shanghai branch")],"Moved to Taito, Tokyo when he married.\n1977: one daughter born.\n1988: divorced.\nNow single and living in Shanghai."),
11:("Chinatsu Morisawa","Nov. 24, 1981 (16)  Sagittarius","Nagoya, Aichi","B",[('1988',"Graduated from Umegaoka Kindergarten"),('1994',"Graduated from Senka Elementary"),('1997',"Graduated from Kasuga Junior High"),G[3]],"Mother heads a jewelry design school. Moved here when its Yokohama branch opened.\nOwns over 500 accessories.\nPerfect attendance for all 6 years of elementary."),
12:("Mayumi Yamaji","May 25, 1981 (17)  Gemini","Gojo, Nara","O",[('1988',"Graduated from Hikawa Kindergarten")]+G[1:],"1988: moved to Yokohama as her father ran for the Upper House. Always in the top 3 in 1st-year grades.\nFather is a Takekawa Prize-winning novelist; mother heads the Senkawa school of flower arranging."),
13:("Machiko Yoshikawa","Dec. 26, 1972 (25)  Capricorn","Kanazawa, Ishikawa","A",[('1995',"Graduated in English lit. from Yotsuigawa Univ."),('1996',"Taught at a private boys' school in Tokyo"),('1997',"Resigned at end of school year for personal reasons; English teacher at the Academy")],"Took time off university to study in America (drama major, Red River University).\nWhy she left the boys' school is unknown.\nFather is a diplomat."),
14:("Yukino Wada","Mar. 19, 1982 (16)  Pisces","Yokohama, Kanagawa","A",G,"Class representative.\nIn the 2nd term of her 1st year, switched from the pop music club to the archery club.\nFather manages the Yokohama branch of Hishinuma Bank."),
}
def cv(n):
    nm,b,pl,bt,h,nt=C[n]; o=dec(R3[n]); im=Image.new('RGB',(288,176),BGC); D=ImageDraw.Draw(im); g=(90,90,90)
    im.paste(o.crop((16,7,55,55)),(16,7)); L=lambda *a: D.line(a,fill=g)
    D.rectangle((15,6,274,170),outline=g); L(55,6,55,55); L(55,23,274,23); L(55,39,274,39); L(15,55,274,55); L(15,113,274,113); L(87,6,87,39); L(87,39,87,55); L(206,39,206,55); L(248,39,248,55)
    a=dict(font=FN,color=K); T=lambda r,t,s=10,**k: text(im,r,t,size=s,vc=True,**{**a,**k})
    T((58,8,28,14),'Name'); T((58,24,28,14),'Born'); T((58,40,28,14),'From'); T((92,8,180,14),nm,11,bold=1); T((92,24,180,14),b); T((92,40,112,14),pl); T((209,40,38,14),'Blood type',9,smin=7); T((254,40,18,14),bt)
    T((18,57,36,12),'History',9,bold=0); T((18,115,36,12),'Notes',9)
    s=9.5
    while 1:
        ls=[len(layout(t,186,FN,s)) for y,t in h]
        if sum(ls)*s*1.16<=56 or s<8: break
        s-=.25
    y=57; lh=min(13.4,55/sum(ls))
    for (yr,t),c in zip(h,ls):
        text(im,(56,y,26,14),yr,size=s,fit=False,**a); text(im,(84,y,187,60),t,size=s,lead=lh/s,fit=False,**a); y+=lh*c
    text(im,(56,115,216,55),nt,size=9.5,lead=1.2,**a)
    return im
def cover(n):
    im=dec(R3[0]).copy(); D=ImageDraw.Draw(im); D.rectangle((94,50,250,61),fill=BGC); D.rectangle((40,100,280,114),fill=BGC); D.rectangle((44,131,280,152),fill=BGC)
    a=dict(font='arial.ttf',color=K); D.line((94,62,245,62),fill=(150,150,150)); text(im,(97,48.6,150,14),'OCTOBER 2, 1998',size=11.3,**a); text(im,(44,101,200,12),f'^{n} pages (including this one)',size=9,**a)
    text(im,(46,131,204,24),'Here is what you asked for.' if n==2 else f"Here are the r\u00e9sum\u00e9s of the people you asked about,\nand some material on {H}.",size=9,**a); return im
def blank(): return Image.new('RGB',(288,176),BGC)
a=dict(font=FN,color=K); s1=blank(); text(s1,(18,5,260,18),'<< Reimei Girls\' Academy High School >>',size=13,**a)
text(s1,(18,28,54,14),'Address',size=10,**a); text(s1,(74,28,206,28),'267 Yamate-cho, Naka-ku, Yokohama,\nKanagawa 231-0862',size=10,**a)
text(s1,(18,56,54,14),'Principal',size=10,**a); text(s1,(74,56,206,14),'Yunosuke Usami      (446 girls, general course)',size=10,**a); text(s1,(18,72,54,14),'History',size=10,**a)
for i,(y,t) in enumerate([('1903','Founded as Yamate Girls\' School'),('1946','Renamed Reimei Girls\' Academy'),('1947','Junior high added in the school reforms'),('1948','High school added'),('1949','Kindergarten and elementary added'),('1991','Buildings completely rebuilt; school\nuniform redesigned at the same time')]): text(s1,(74,72+i*14.2,30,14),y,size=10,**a); text(s1,(104,72+i*14.2,178,28),t,size=10,**a)
s2=blank(); text(s2,(20,9,254,160),"[Our basic principles]\nBuilt on the founding spirit of \"honesty, diligence and compassion\", we aim to raise independent women with grace and dignity.\nIn a homelike atmosphere, we provide continuous education from kindergarten to junior college and university.\n[What makes us special]\nWe stress education of the \"heart\", with many elective hours of music, art, calligraphy and so on to foster a rich sensibility.\n[After graduation]\nMore than half of our students go on to our affiliated junior college and university.",size=10.5,**a)
if __name__=='__main__':
    P={i:cv(i) for i in range(1,15)}; P[15]=s1; P[16]=s2
    sheet(put('RIREKI3',{0:cover(17),**P}),'RIREKI3')
    rest=[P[i] for i in range(1,17) if i!=6]
    sheet(put('RIREKI1',dict(enumerate([cover(16)]+rest))),'RIREKI1'); sheet(put('RIREKI2',dict(enumerate([cover(2),P[6],cover(16)]+rest))),'RIREKI2')
