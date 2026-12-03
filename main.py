import json,re,os,glob
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
K='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
M=dict(zip(K[::2],K[1::2]))
os.makedirs('/output',exist_ok=1)
for p in glob.glob('/input/*.in'):
 d=json.load(open(p,encoding='u8'));m={w.lower()for w in W(d['message'])if len(w)>2};r=[];l=''
 for h in d['history']:
  if h[5]==' ':
   t=h[6:]
   if any(len(w)>2 and w.lower()in m for w in W(t)):
    [r.append(n)for n in N(t)if n not in r]
  else:l=h[11:]
 y=d['name']+' '+M[d['mood']]+(' '+' '.join(r)if r else'')
 if l and[w.lower()for w in W(y)]==[w.lower()for w in W(l)]:y+=' ok'
 e=[]
 for n in N(d['message']):
  if not e or len(e[-1])+len(n)>99:e.append(n)
  else:e[-1]+=' '+n
 open('/output/'+p[7:-2]+'out','w').write(json.dumps({'reply':y,'remember':e})+'\n')
