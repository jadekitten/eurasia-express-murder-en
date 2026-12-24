# (name, romaji name, now, with, first, with, note-below) , right side
def P(name,now,w1,first,w2,right,extra=None): return dict(name=name,left=f"●Room now → {now}\n|12|({w1})\n●First room → {first}"+(f"\n|12|({w2})" if w2 else ''),right=right,extra=extra)
J={
1:P("Chinatsu Morisawa","101","with Kyoko","105","with Kyoko","★Student, Class 2-A\n\n○Collects accessories\n\n○Doesn't seem to quite fit in with the others."),
2:P("Kyoko Tamiya","101","with Chinatsu","105","with Chinatsu","★Student, Class 2-A\n◎Captain of the basketball club\n\n○Can play the violin too.\n(They say she won a contest)\n\n○The whole class trusts her sooo much."),
3:P("Sanae Doihara","102","with Ms. Yoshikawa","106","with Haruka","★Student, Class 2-A\n\n◎{u}She was the first to find Mr. Usami's body.{u}\n\n○Quiet and serious.\n\n○Studies hard."),
4:P("Machiko Yoshikawa","102","with Sanae","102","with Ms. Shinohara","★Homeroom teacher, 2-A\n◎Teaches English\n◎Runs the drama club\n\n○A very serious teacher.\n(So serious that she sometimes misses the point.)\n○Rumor has it her glasses are just for show.","|14|↑\nShe teaches home ec!!"),
5:P("Haruka Sano","103","with Mayumi","106","with Sanae","★Student, Class 2-A\n\n○Always on her own.\n\n○Seems to get along well with Kyoko.\n\n○I haven't talked with her much, so I don't know any more...\n>Sorry."),
6:P("Mayumi Yamaji","103","with Haruka","103","with Yuri Etoh","★Student, Class 2-A\n\n○Grown-up. Seems to have it all together.\n\n○Everybody trusts her.\n\n○There's something a bit gloomy about her."),
7:P("Amiko Hongo","104","with Yukino","104","with Yukino","★Student, Class 2-A\n\n○Loves anything new.\n\n○Good at everything.\n\n○She doesn't seem to know it, but she's got real talent.\n\n○Adores gossip!!"),
8:P("Yukino Wada","104","with Amiko","104","with Amiko","★Student, Class 2-A\n◎Class representative\n\n○A serious girl.\n\n○I think she can be a little timid."),
9:P("Tsubasa Kataoka","105","with the Detective","301","rear cars","★Student, Class 2-A\n\n○If you want to talk things over with me, let's do it in Room 105, okay?\n\nWe WILL find the killer!\nLet's go for it!!"),
10:P("Keisuke Usami","106","left as it was found","101","with Mr. Nishikura","★Homeroom teacher, 2-B\nRan the tennis and ski clubs\n\n○Friendly and fun to talk to. He was popular.\nIt's hard having to say \"{u}was{u}\".\nBut why did he go to Room 106??"),
11:P("Ryohei Mabuchi","crew room","","crew room","in the rear cars","★Attendant on the Eurasia Express\n(In charge of the cabins in the rear cars)\n\n○I don't know anything else about him."),
12:P("Kaoru Ibuki","lounge","with Mr. Nishikura","205","rear cars","★School physician, Reimei Girls' Academy\n◎Not a school nurse, but a real doctor.\n\n○Kind of cool\n○Knows a lot about art\n○Always reading a book."),
13:P("Koichi Nishikura","lounge","with Dr. Ibuki","101","with Mr. Usami","★Homeroom teacher, 2-C\n◎Teaches chemistry\n◎Runs the calligraphy and hiking clubs\n\n○Reads nothing but detective novels.\n○Bad at sports.\n○Sweats a lot.\n○Has quite a temper.","\n{u}They say he ♥ Dr. Ibuki{u}"),
14:P("Yuri Etoh","unknown","still in the rear cars","103","with Mayumi","★Student, Class 2-A\n\n○A tomboy, bursting with energy.\n\n○The connecting door stopped opening, so she hasn't come back from the rear cars."),
15:P("Karen Asari","unknown","still in the rear cars","lounge","at the counter bar","★Attendant on the Eurasia Express\n(Serves at the counter bar)\n\n○I don't know anything else about her."),
}
J[11]['left']="●Room now\n|12|→ crew room\n●First room\n|12|→ crew room in the rear cars"
J0="I only transferred to Reimei Girls' Academy a little while ago, but here's what I know about the people in these cars.\n\nI hope it helps."
