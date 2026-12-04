import json,os,re
w=re.compile(r'\w+').findall
def N(s):return[x for x in w(s)if x[0].isupper()]
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
n,m,h,g=d.values()
b=[x[6:]for x in h if x[0]=='u'and{y.lower()for y in w(x[6:])if y[2:]}&{z.lower()for z in w(g)if z[2:]}]
M=dict(zip('hap sad tir anx ang exc lon bor'.split(),'yay sorry rest breathe vent thrilling company game'.split()))
c=[x[11:]for x in h if x[0]=='c']
t=' '.join(y for x in b for y in N(x))
s=n+' '+M[m[:3]]
if t:s+=' '+t
if c and w(s.lower())==w(c[-1].lower()):s+=' again'
open('/output/'+i[:-2]+'out','w').write(json.dumps({'reply':s,'remember':N(g)}))
