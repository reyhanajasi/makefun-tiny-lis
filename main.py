import bisect,glob
a,w=map(int,open(f:=glob.glob('/input/*')[0]).read().split()[1:]),open('/out'+f[3:-2]+'out','w').write
for n in a:
 t=[]
 for _ in' '*n:x=next(a);t[(p:=bisect.bisect(t,x-1)):p+1]=x,
 w(f'{len(t)}\n')