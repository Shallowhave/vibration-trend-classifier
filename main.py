import os,json,math
def m(a):
 a=sorted(a);n=len(a);return a[n//2]if n%2 else(a[n//2-1]+a[n//2])/2
def q(a):
 a=sorted(a);return a[int(.75*(len(a)-1))]
def B(y):
 n=len(y);p=[0]
 for z in y:p+=[p[-1]+z]
 b=(-9e9,6)
 for k in range(6,n-6):
  d=(p[n]-p[k])/(n-k)-p[k]/k
  if d>b[0]:b=(d,k)
 return b
def F(t,v):
 n=len(t);y=[math.log(x)for x in v];s=sorted(v);g=0;i=-1
 for j in range(n-1):
  d=math.log(s[j+1]/s[j])
  if d>g:g,i=d,j
 h=None
 if g>.35:
  L=[x for x in v if x<=s[i]];H=[x for x in v if x>s[i]];a=m(L);b=m(H)
  A=[x for x,z in zip(t,v)if z<=s[i]];C=[x for x,z in zip(t,v)if z>s[i]]
  o=sum(1 for x in A if C[0]<x<C[-1])
  if a<b/3 and(o>=5 or o>=.2*len(A)or b/a>15):h=math.sqrt(s[i]*s[i+1])
 if h is None and s[0]<m(v)/4:h=s[0]*3
 a=[(r,w,z)for r,w,z in zip(t,v,y)if h is None or w>h];N=len(a)
 if N<15:return'insufficient_data',None
 T=[x[0]for x in a]
 if T[-1]-T[0]<14:return'insufficient_data',None
 Y=[x[2]for x in a];P=m(Y[:-5])if N>5 else m(Y);k=0
 while k<N and Y[N-1-k]>P+.35:k+=1
 if 2<=k<=5 and T[-1]-(T[N-1-k]+T[N-k])/2<7:
  R=[m(Y[max(0,j-2):min(N-k,j+3)])for j in range(N-k)]
  if m(Y[N-k:])>=q(R)+.35 and B(Y[:N-k])[0]<.14:return'insufficient_data',None
 o=[];M=N
 for j,(r,w,z)in enumerate(a):
  if 0<j<M-1:
   x,z2=a[j-1][1],a[j+1][1]
   if w>2.5*x and w>2.5*z2:continue
   if w<x/2.5 and w<z2/2.5:continue
  o.append((r,z))
 if len(o)<13:return'no_change',None
 t=[x[0]for x in o];y=[x[1]for x in o];n=len(o)
 b0=m(y[:6]);b1=m(y[-7:]);d=b1-b0
 r5=[m(y[max(0,j-2):min(n,j+3)])for j in range(n)]
 ds,kk=B(y)
 M10=m(y[:10]);sg=1.4826*m([abs(z-M10)for z in y[:10]]);th=b0+max(.15,2*sg)
 def D(l,r,s=8):
  for j in range(s,n):
   if r[j]>l and all(r[q]>l for q in range(j,min(n,j+3))):return j
  return None
 dep=D(th,r5);p5=r5.index(max(r5))
 def S(p,k):
  if not(6<=k<=n-7):return False
  if p-b0<=.45 or p-b1<=.3:return False
  e=m(y[max(0,k-7):k])
  return p-e>.45 and b1-e<.4
 if dep is not None:
  u=t[dep];j=n-1
  for x in range(dep,n):
   if t[x]>=u+7:j=x;break
  if b1-m(y[j:min(n,j+7)])>.15:return'sustained_rise',u
  if S(max(r5),p5):
   l=b0+.5*(max(r5)-b0);w=D(l,r5)
   return'spike_recovery',t[w]if w is not None else u
  if d>=.1:
   e=m(y[max(0,dep-7):dep]);f=m(y[dep:min(n,dep+7)])
   if f-e>=.12:return'step_stable',u
   return'step_stable',min(u,t[kk])if abs(u-t[kk])<=7 else t[kk]
 if ds>=.14 and d>=.1:
  X=t[kk:];Z=y[kk:];mx=sum(X)/len(X);my=sum(Z)/len(Z)
  sl=sum((a-mx)*(b-my)for a,b in zip(X,Z))/sum((a-mx)**2 for a in X)
  if sl*(t[-1]-t[kk])>.4:return'sustained_rise',t[kk]
  if sl*(t[-1]-t[kk])<-.3 and S(max(r5),p5):return'spike_recovery',t[kk]
  return'step_stable',t[kk]
 r3=[m(y[j:min(n,j+3)])for j in range(n)];r=0;k3=-1;p3=-9e9
 for j in range(n):
  if r3[j]>b0+.35:
   r+=1
   if r>=2 and r3[j]>p3:p3=r3[j];k3=j
  else:r=0
 if k3>=0 and S(p3,k3):
  l=b0+.5*(p3-b0);w=D(l,r5)
  return'spike_recovery',t[w]if w is not None else t[k3]
 return'no_change',None
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f));l,o=F(d['timestamps'],d['values'])
  os.makedirs(O,exist_ok=True)
  json.dump({'label':l,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
