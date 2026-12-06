import json,os
m=lambda x:sorted(x)[len(x)//2]
def S(t,v):
 A=max(v);T=[(x,y)for x,y in zip(t,v)if y>A/8];a,b=zip(*T);n=len(a)
 if n<15 or a[-1]<a[0]+14:return'insufficient_data',None
 p=b[:n//5];B=m(p);D=m([abs(x-B)for x in p])
 j=0
 while j<n:
  if b[j]>1.55*B:
   l=j
   while l<n-1 and b[l+1]>1.55*B:l+=1
   if l>j and max(b[j:l+1])>1.8*B and l<n-7 and .7*B<m(b[l+1:l+11])<1.3*B:return'spike_recovery',a[j]
   j=l+1
  else:j+=1
 L=1.12*B;H=max(L,B+3*D);o=z=-1
 for y in range(5,n-5):
  f=m(b[y:y+5]);g=m(b[y+5:y+13])
  if f>L and g>L:
   if o<0:o=y
   if f>H and g>H:z=y;break
 o=max(z,o)
 if o+1 and m(b[o:])>1.15*B:
  r=n-o;E=m(b[o:o+r//4]);W=m(b[o+3*r//4:])
  return('sustained_rise'if W>1.3*E else'step_stable'),a[o]
 return'no_change',None
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 d=json.load(open(I+'/'+f));l,o=S(*d.values());open(O+'/'+f[:-2]+'out','w').write(json.dumps({'label':l,'onset_time':o}))
