import json,os
f=os.listdir('/input')[0]
t,v=json.load(open('/input/'+f)).values()
M=sorted(v)[len(v)//2]
T,V=zip(*[p for p in zip(t,v)if p[1]>=M/3])
n=len(V)
L='insufficient_data'
o=None
if n>14<T[-1]-T[0]:
 b=sorted(V[:n//4])[n//8]
 e=sorted(V[-5:])[2]
 G=bytes(y>b*1.15 for y in V)
 a=G.rfind(b'\1'*6)
 if a>=0:
  u=G.rfind(0,0,a)+1
  L='spike_recovery'if max(V)>1.3*e<1.6*b*1.3 else'sustained_rise'if V[u+5]<(b+e)/2 else'step_stable'
  o=T[u]
 elif V[-2]<=b*1.3:L='no_change'
json.dump({'label':L,'onset_time':o},open('/output/'+f[:-2]+'out','w'))
