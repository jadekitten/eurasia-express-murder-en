import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from iso import Disc
for i in range(1,5):
    d=Disc(f'Eurasia Express Satsujin Jiken (Japan) (Disc {i}).bin')
    for n,l,z,fl,a in d.walk():
        if fl&2 or n.endswith('.STI'): continue
        p=f'work/orig/d{i}/{n}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d.data(l,z))
