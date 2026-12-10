from bisect import*
import os
p='/input/'+os.listdir('/input')[0]
t=map(int,open(p).read().split())
r=[]
for _ in range(next(t)):
 d=[]
 for x in [next(t) for _ in range(next(t))]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 r+=[len(d)]
os.makedirs('/output',exist_ok=True)
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(map(str,r)))
