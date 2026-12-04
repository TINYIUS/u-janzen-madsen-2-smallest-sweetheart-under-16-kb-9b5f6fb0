import os,json,re
L=lambda s:{y for y in w(s.lower())if y[2:]}
N=lambda s:[x for x in w(s)if x[0].isupper()]
w=re.compile(r'\w+').findall
i=os.listdir('/input')[0]
n,m,h,g=json.load(open('/input/'+i)).values()
p=0
s=[n,'yay sorry rest breathe vent thrilling company game'.split()['hapsadtiranxangexclonbor'.find(m[:3])//3]]
for x in h:
 if x[0]<'t':p=w(x[11:].lower())
 elif L(x[6:])&L(g):s+=N(x[6:])
s=' '.join(s)
if p and w(s.lower())==p:s+=' again'
json.dump(dict(reply=s,remember=N(g)),open('/output/'+i[:-2]+'out','w'))
