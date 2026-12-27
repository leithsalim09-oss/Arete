"""The close-up surfaces for the live drive: tarmac, grass and gravel (rgb: colour, alpha is not used; *_n: slope in r,g and height in b), and the crowd. python tex.py"""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__));OUT=HERE+'/out/';os.makedirs(OUT,exist_ok=True);rng=np.random.default_rng(5);S=1024
def stones(n,seed):
    # nearest two points on a wrapping sheet: gives each stone a rounded shape and an id
    r=np.random.default_rng(seed);g=n;P=(np.stack(np.meshgrid(np.arange(g),np.arange(g),indexing='ij'),-1)+r.random((g,g,2)));y,x=np.meshgrid(np.arange(S)*g/S,np.arange(S)*g/S,indexing='ij');d1=np.full((S,S),9.,'f4');d2=d1.copy();ident=np.zeros((S,S),'f4');val=r.random((g,g)).astype('f4');iy,ix=y.astype(int),x.astype(int)
    for a in(-1,0,1):
        for b in(-1,0,1):
            cy,cx=iy+a,ix+b;q=P[cy%g,cx%g];d=np.hypot(q[...,0]+(cy-cy%g)-y,q[...,1]+(cx-cx%g)-x).astype('f4');m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));ident=np.where(m,val[cy%g,cx%g],ident);d1=np.where(m,d,d1)
    return np.clip((d2-d1)*1.6,0,1),ident
def cloud(f,seed,o=4):
    r=np.random.default_rng(seed);z=np.zeros((S,S));fy=np.fft.fftfreq(S)[:,None]*S;fx=np.fft.fftfreq(S)[None]*S;k=np.hypot(fy,fx);h=np.fft.ifft2(np.fft.fft2(r.standard_normal((S,S)))*np.where(k>0,1/(1+(k/f)**1.6),0)).real;return (h-h.min())/(h.max()-h.min())
def save(n,col,h,k,rough=None):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    Image.fromarray(np.clip(col*255,0,255).astype('u1')).save(OUT+n+'.webp',quality=86,method=5);Image.fromarray(np.clip(np.stack([gx*.5+.5,gy*.5+.5,h],-1)*255,0,255).astype('u1')).save(OUT+n+'_n.webp',quality=88,method=5)
a,ia=stones(150,1);b,ib=stones(70,2);c=cloud(9,3)
h=np.clip(a**.6*(.55+.45*ia),0,1)*.75+.25*b**.5*(ib>.72);t=.32+.30*ia*h+.16*(ib>.72)*b+.18*(c-.5);t=t*(.45+.55*h);save('tarmac',np.stack([t,t*1.01,t*1.05],-1),h,1.6)
g,ig=stones(44,4);g2,ig2=stones(96,6);m=(ig>.35);h=np.where(m,g**.55,.0)*.8+.2*g2**.6;q=(.42+.5*np.where(m,ig,ig2))*(.35+.65*h);save('gravel',np.stack([q*1.05,q*.9,q*.68],-1),h,2.2)
# grass: thousands of blades, wrapped at the edges
im=Image.new('RGB',(S,S),(18,26,11));hi=Image.new('L',(S,S),30);d=ImageDraw.Draw(im);dh=ImageDraw.Draw(hi)
for i in range(52000):
    x,y=rng.random(2)*S;an=rng.normal(-1.2,.9);l=rng.uniform(9,24);z=i/52000;v=(.35+.65*z)*rng.uniform(.75,1.15);col=(int(58*v+rng.uniform(0,16)),int(88*v+rng.uniform(0,10)),int(30*v));x2,y2=x+np.cos(an)*l,y+np.sin(an)*l
    for ox in((0,-S) if x2>S or x>S-25 else (0,S) if x<25 else (0,)):
        for oy in((0,S) if y<25 or y2<0 else (0,-S) if y>S-25 else (0,)): d.line((x+ox,y+oy,x2+ox,y2+oy),fill=col,width=2);dh.line((x+ox,y+oy,x2+ox,y2+oy),fill=int(60+180*z),width=2)
save('grass',np.asarray(im)/255.,np.asarray(hi.filter(ImageFilter.GaussianBlur(.7)))/255.,1.2)
# the crowd: four rows of 32 people, seen from the track
W,H=2048,512;im=Image.new('RGB',(W*2,H*2),(7,8,11));d=ImageDraw.Draw(im);C=[(150,28,32),(30,52,120),(200,196,188),(34,36,42),(70,74,84),(190,140,40),(26,84,66),(120,122,130),(16,18,24),(210,90,40)];K=[(224,180,150),(196,142,108),(140,94,66),(92,60,44),(236,200,176)]
for r in range(4):
    for i in range(32):
        if rng.random()<.07: continue
        x=(i+.5+rng.normal(0,.09))*128;y=(r+1)*256;s=rng.uniform(.92,1.08);c=C[rng.choice(10,p=[.12,.12,.13,.17,.13,.04,.05,.09,.11,.04])];k=K[rng.integers(5)];sh=lambda c,f:tuple(int(v*f) for v in c);hy=y-168*s
        d.rounded_rectangle((x-48*s,y-128*s,x+48*s,y+40),30,fill=c);d.polygon([(x-10,y-126*s),(x+10,y-126*s),(x,y-96*s)],fill=sh(k,.8));d.rounded_rectangle((x-48*s,y-104*s,x-27*s,y+30),10,fill=sh(c,.72));d.rounded_rectangle((x+27*s,y-104*s,x+48*s,y+30),10,fill=sh(c,.72));d.rectangle((x-11,y-142*s,x+11,y-120*s),fill=sh(k,.7))
        if rng.random()<.16:
            for e in((-1,1) if rng.random()<.5 else (1,)): d.line((x+e*40*s,y-112*s,x+e*58*s,y-190*s),fill=c,width=20);d.ellipse((x+e*58*s-12,y-206*s,x+e*58*s+12,y-182*s),fill=k)
        d.ellipse((x-23*s,hy-29*s,x+23*s,hy+29*s),fill=k);hair=sh((60,42,30),rng.uniform(.3,1.5)) if rng.random()<.7 else C[rng.integers(10)];d.pieslice((x-25*s,hy-32*s,x+25*s,hy+22*s),180,360,fill=hair);d.rectangle((x-23*s,hy-8,x-17*s,hy+8),fill=hair);d.rectangle((x+17*s,hy-8,x+23*s,hy+8),fill=hair)
a=np.asarray(im.resize((W,H),Image.LANCZOS)).astype('f4');v=np.linspace(0,1,128)[None].repeat(4,0).ravel()[:,None,None];a*=1.12-.55*v**2.2;Image.fromarray(np.clip(a,0,255).astype('u1')).save(OUT+'crowd.webp',quality=86,method=5)
