from json import load,dump
from os import getenv
from pathlib import Path
import re

p=lambda s:Path(getenv('MAKEFUN_'+s.upper()+'_DIR')or'/'+s)
j=' '.join
w=re.compile(r'\w+').findall
n=lambda t:[x for x in t if x!='I' and x[0].isupper()]
k=lambda t:{x.lower() for x in t if len(x)>2}
for f in p('input').glob('*.in'):
 u,m,h,s=load(f.open('rb')).values()
 s=w(s)
 a=n(s)
 b=k(s)
 r=j(dict.fromkeys(n(x for l in h if l.startswith('user: ') and k(t:=w(l[6:]))&b for x in t)))
 m='yay hug nap safe vent hype alone game'.split()['apadirnxngxconor'.index(m[1:3])//2]
 dump(dict(reply=f"{u}, {m}! tell me more {r}.",remember=a and[j(a)]),open(p('output')/(f.name[:-3]+'.out'),'w'))
