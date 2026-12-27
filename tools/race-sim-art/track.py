"""The circuit: straights joined by true-radius corners. Metres. Driven clockwise, start line at s=0."""
import numpy as np
V=[(-640,0,48),(-610,150,55),(-800,250,70),(-770,520,130),(-420,560,95),(-335,300,55),(-150,235,42),(-60,540,110),
   (260,590,140),(330,410,45),(210,300,42),(420,180,60),(640,420,80),(860,520,75),(930,300,150),(800,0,120)]
def build(step=2.0):
    n=len(V);pts=[]
    P=np.array([v[:2] for v in V],float)
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n];r=V[i][2]
        u=(a-b)/np.linalg.norm(a-b);w=(c-b)/np.linalg.norm(c-b)
        th=np.arccos(np.clip(u@w,-1,1));t=r/np.tan(th/2)
        m=min(np.linalg.norm(a-b),np.linalg.norm(c-b))
        p0=b+u*t;bis=(u+w)/np.linalg.norm(u+w);cen=b+bis*r/np.sin(th/2)
        a0=np.arctan2(*(p0-cen)[::-1]);p1=b+w*t;a1=np.arctan2(*(p1-cen)[::-1])
        d=(a1-a0+np.pi)%(2*np.pi)-np.pi
        k=max(6,int(abs(d)*r/2))
        for j in range(k+1):
            q=a0+d*j/k;pts.append(cen+r*np.array([np.cos(q),np.sin(q)]))
    pts=np.array(pts+[pts[0]])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    N=int(s[-1]/step);t=np.linspace(0,s[-1],N,endpoint=False)
    q=np.c_[np.interp(t,s,pts[:,0]),np.interp(t,s,pts[:,1])]
    k=np.exp(-.5*(np.arange(-40,41)/11)**2);k/=k.sum()          # ease into the corners, as real ones do
    q=np.c_[[np.convolve(np.r_[q[-40:,i],q[:,i],q[:40,i]],k,'valid') for i in (0,1)]].T
    s0=np.argmin(np.hypot(q[:,0]-60,q[:,1]));q=np.roll(q,-s0,0)
    return q
def frame(q):
    d=np.roll(q,-1,0)-np.roll(q,1,0);d/=np.linalg.norm(d,axis=1)[:,None]
    n=np.c_[-d[:,1],d[:,0]] # left of travel
    a=np.unwrap(np.arctan2(d[:,1],d[:,0]));st=np.linalg.norm(np.roll(q,-1,0)-q,axis=1).mean()
    k=(np.roll(a,-3)-np.roll(a,3));k=(k+np.pi)%(2*np.pi)-np.pi
    return d,n,k/(6*st)
def turns(q,k,thr=1/260):
    N=len(q);on=np.abs(k)>thr;out=[];i=0
    s=[j for j in range(N) if on[j] and not (on[j-1] and np.sign(k[j])==np.sign(k[j-1]))]
    for a in s:
        b=a
        while on[b%N] and np.sign(k[b%N])==np.sign(k[a]): b+=1
        if b-a>8: out.append((a,b,int(np.sign(k[a]))))
    return out
