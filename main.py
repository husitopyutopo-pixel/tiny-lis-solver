# Reads the single /input/<id>.in file and writes T LIS lengths to /output/<id>.out.
# Deterministic: same input always yields the same output; no stdin, stdout, or network.
# Strictly increasing subsequence via bisect_left on smallest possible tail values, O(N log N).
from bisect import bisect_left
import os
f=os.listdir('/input')[0]
a=list(map(int,open('/input/'+f).read().split()))
t=a[0]
i=1
r=[]
for _ in range(t):
 n=a[i];i+=1
 d=[]
 for x in a[i:i+n]:
  k=bisect_left(d,x)
  if k==len(d):d.append(x)
  else:d[k]=x
 i+=n
 r.append(str(len(d)))
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n')
