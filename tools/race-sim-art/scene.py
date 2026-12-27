import bpy,sys,math,json,random,numpy as np
sys.path.insert(0,HERE)
from track import *
random.seed(4);rng=np.random.default_rng(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
q=build();d,n,k=frame(q);T=turns(q,k);N=len(q);ST=np.linalg.norm(q[1]-q[0])
W=8.6
# ---------- materials
def mat(name,col=(.1,.1,.1),rough=.8,emit=None,power=0,attr=False,spec=.3):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if emit: b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=power
    if attr:
        a=m.node_tree.nodes.new('ShaderNodeVertexColor');a.layer_name='c';m.node_tree.links.new(a.outputs[0],b.inputs['Base Color'])
        if attr=='e': m.node_tree.links.new(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=power
    return m
def noisy(m,c1,c2,scale,detail=8,lo=.35,hi=.65,bump=0,bscale=None,rough=None,attr=False):
    t=m.node_tree;L=t.links.new;N_=t.nodes.new;b=t.nodes['Principled BSDF']
    g=N_('ShaderNodeNewGeometry');x=N_('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=detail;L(g.outputs['Position'],x.inputs['Vector'])
    r=N_('ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[1].position=hi;r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);L(x.outputs[0],r.inputs[0])
    out=r.outputs[0]
    if attr:
        a=N_('ShaderNodeVertexColor');a.layer_name='c';mx=N_('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(out,mx.inputs[6]);L(a.outputs[0],mx.inputs[7]);out=mx.outputs[2]
    L(out,b.inputs['Base Color'])
    if bump:
        y=N_('ShaderNodeTexNoise');y.inputs['Scale'].default_value=bscale;y.inputs['Detail'].default_value=3;L(g.outputs['Position'],y.inputs['Vector']);u=N_('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;L(y.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
    if rough:
        z=N_('ShaderNodeTexNoise');z.inputs['Scale'].default_value=rough[2];z.inputs['Detail'].default_value=6;L(g.outputs['Position'],z.inputs['Vector']);rr=N_('ShaderNodeMapRange');rr.inputs['From Min'].default_value=.42;rr.inputs['From Max'].default_value=.6;rr.inputs['To Min'].default_value=rough[0];rr.inputs['To Max'].default_value=rough[1];L(z.outputs[0],rr.inputs['Value']);L(rr.outputs[0],b.inputs['Roughness'])
    return m
GRASS=noisy(mat('grass',rough=1,spec=.05),(.02,.036,.016),(.045,.068,.028),.012)
VERGE=noisy(mat('verge',rough=1,spec=.05),(.022,.046,.016),(.036,.066,.022),.06)
TAR=noisy(mat('tar',spec=.5),(.027,.028,.031),(.036,.037,.041),.35,bump=.5,bscale=26,rough=(.16,.55,.12),attr=True)
RUN=noisy(mat('run',spec=.4),(.05,.052,.058),(.075,.077,.083),.1,rough=(.35,.7,.1))
GRAV=noisy(mat('grav',rough=1,spec=.1),(.13,.105,.075),(.25,.21,.15),.5,bump=.6,bscale=5)
PAINT=mat('paint',(.75,.75,.75),.45);KERB=mat('kerb',rough=.45,attr=True);CONC=mat('conc',(.22,.22,.23),.8);DARK=mat('dark',(.03,.032,.036),.6)
STEEL=mat('steel',(.3,.31,.33),.4);TREE=noisy(mat('tree',rough=1,spec=.05),(.012,.030,.012),(.045,.08,.03),.12)
CROWD=mat('crowd',rough=.9,attr=True);FLASH=mat('flash',(1,1,1),emit=(.85,.92,1),power=60);HEAD=mat('head',(1,1,1),emit=(.92,.96,1),power=140)
GAR=mat('garage',(.6,.6,.6),emit=(1,.93,.82),power=5);GLASS=mat('glass',(.05,.05,.05),.1,emit=(1,.78,.5),power=1.5);STRIPL=mat('stripl',(1,1,1),emit=(.9,.95,1),power=16)
WARM=mat('warm',(1,1,1),emit=(1,.62,.3),power=30);BOARD=mat('board',(.02,.024,.03),.4);TRUCK=mat('truck',rough=.4,attr=True)
# ---------- mesh helpers
def mesh(name,v,f,m,col=None,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]);me.materials.append(m)
    if col is not None:
        a=me.color_attributes.new('c','FLOAT_COLOR','CORNER');li=np.concatenate([np.full(len(p),i) for i,p in enumerate(f)]) if len(col)==len(f) and len(col)!=len(v) else np.array([i for p in f for i in p])
        c=np.c_[np.asarray(col,float)[li],np.ones(len(li))];a.data.foreach_set('color',c.ravel())
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(f))
    o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
def pt(i,o,z=0): i=i%N;return (q[i,0]+n[i,0]*o,q[i,1]+n[i,1]*o,z)
def strip(name,i0,i1,oa,ob,z,m,col=None,za=None,cols=None):
    I=list(range(i0,i1+1));fa=oa if callable(oa) else (lambda i:oa);fb=ob if callable(ob) else (lambda i:ob)
    v=[];f=[]
    for j,i in enumerate(I): v+= [pt(i,fa(i),z),pt(i,fb(i),z if za is None else za)]
    f=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(len(I)-1)]
    return mesh(name,v,f,m,None if col is None else [col(i) for i in I[:-1]])
def box(cx,cy,cz,sx,sy,sz,m,ang=0,name='box'):
    c,s=math.cos(ang),math.sin(ang);v=[(cx+c*x*sx/2-s*y*sy/2,cy+s*x*sx/2+c*y*sy/2,cz+z*sz/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    return mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
class Batch:
    def __init__(s): s.v=[];s.f=[];s.c=[]
    def box(s,c,sz,ax,ay,col=(1,1,1)):
        b=len(s.v);c=np.array(c,float)
        for x in(-1,1):
            for y in(-1,1):
                for z in(-1,1): s.v.append(tuple(c+np.array([ax[0]*x*sz[0]/2+ay[0]*y*sz[1]/2,ax[1]*x*sz[0]/2+ay[1]*y*sz[1]/2,z*sz[2]/2])))
        for p in [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: s.f.append(tuple(b+t for t in p));s.c.append(col)
    def done(s,name,m,c=False):
        if s.v: mesh(name,s.v,s.f,m,s.c if c else None)
# ---------- ground
mesh('ground',[(-6000,-6000,-.3),(6000,-6000,-.3),(6000,6000,-.3),(-6000,6000,-.3)],[(0,1,2,3)],GRASS)
strip('verge',0,N,-26,26,-.18,VERGE)
# corners: gravel and tarmac run-off outside, kerbs inside and out
def bump(i,a,b,ea,eb):
    t=(i-(a-ea))/((b+eb)-(a-ea));return max(0,math.sin(math.pi*min(1,max(0,t))))**.55
for ti,(a,b,s) in enumerate(T):
    o=-s; wd=30 if (b-a)*ST>70 else 22
    ea,eb=18,34; i0,i1=a-ea,b+eb
    strip('run',i0,i1,o*(W+.2),lambda i:o*(W+1+11*bump(i,a,b,ea,eb)),-.10+ti*.003,RUN)
    strip('grav',i0+3,i1-3,lambda i:o*(W+1+9*bump(i,a,b,ea,eb)),lambda i:o*(W+2+wd*bump(i,a,b,ea,eb)),-.17+ti*.003,GRAV)
    kc=lambda i:(.62,.02,.02) if (i//2)%2 else (.8,.8,.8)
    strip('ki',a+2,b-1,s*(W-.1),s*(W+1.7),.03,KERB,kc,za=.09)
    strip('ko',b-6,b+20,o*(W-.1),o*(W+1.9),.03,KERB,kc,za=.09)
    strip('ke',a-14,a+3,o*(W-.1),o*(W+1.5),.03,KERB,kc,za=.09)
# tarmac, with the racing line rubbered in darker
line=np.zeros(N)
for a,b,s in T:
    for i in range(a-40,b+46):
        m=(a+b)/2;t=(i-m)/((b-a)/2+34);line[i%N]+=s*5*math.cos(max(-1.0,min(1,t))*math.pi) if abs(t)<1 else -s*0
line=np.clip(line,-5,5);g=np.exp(-.5*(np.arange(-20,21)/7)**2);g/=g.sum();line=np.convolve(np.r_[line[-20:],line,line[:20]],g,'valid')
v=[];f=[];c=[];M=13
for i in range(N):
    for j in range(M):
        o=-W+2*W*j/(M-1);v.append(pt(i,o));e=abs(o-line[i]);x=1.1-.45*math.exp(-(e/2.6)**2);c.append((x,x,x))
for i in range(N):
    for j in range(M-1): a=i*M+j;b=((i+1)%N)*M+j;f.append((a,b,b+1,a+1))
mesh('tar',v,f,TAR,c,True)
for s in(-1,1): strip('edge',0,N,s*(W-.55),s*(W-.2),.02,PAINT)
# ---------- start straight: line, grid, pit lane. The infield (pit side) is n<0 (right of travel)
sx=q[0,0]
def rect(x0,x1,y0,y1,z,m): return mesh('r',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
RUB=mat('rub',(.008,.008,.009),.42,spec=.4)
vv=[];ff=[];cc=[]
for r in range(3):
    for j in range(20):
        b=len(vv);x0=sx-.0+r*.75;y0=-W+j*.75;vv+=[(x0,y0,.025),(x0+.75,y0,.025),(x0+.75,y0+.75,.025),(x0,y0+.75,.025)];ff.append((b,b+1,b+2,b+3));w=.8 if (r+j)%2 else .015;cc.append((w,w,w))
mesh('cheq',vv,ff,KERB,cc)
for i in range(22):
    x=sx+9+i*8;y=2.9 if i%2==0 else -3.3
    rect(x,x+.22,y-1.5,y+1.5,.022,PAINT)
    for yy in(y-1.5,y+1.35): rect(x,x+2.2,yy,yy+.15,.022,PAINT)
    for yy in(-.75,.75): rect(x+1.5,x+14,y+yy-.15,y+yy+.15,.012,RUB)
rect(-520,640,18,30,-.02,RUN)          # pit lane
def ramp(x0,y0,x1,y1,w=6):
    v=[];K=30
    for i in range(K+1):
        t=i/K;e=t*t*(3-2*t);x=x0+(x1-x0)*t;y=y0+(y1-y0)*e;v+=[(x,y-w,-.03),(x,y+w,-.03)]
    mesh('ramp',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(K)],RUN)
ramp(-520,24,-600,8);ramp(640,24,770,6)
rect(-520,640,18,18.25,.0,PAINT);rect(-300,420,29.6,29.8,.0,PAINT)
box(60,12.2,.6,800,.5,1.4,CONC);box(60,12.2,1.36,800,.55,.12,PAINT)
for i in range(24): box(-250+i*27,14.2,1.6,7,1.6,2.9,BOARD);box(-250+i*27,15.05,2.0,5.6,.06,.7,GLASS)
rect(-330,450,30,150,-.05,RUN)
# garages
gx0,gx1=-290,400
box((gx0+gx1)/2,46,9.6,gx1-gx0,26,.6,CONC);box((gx0+gx1)/2,50,4.6,gx1-gx0,17,9.2,DARK)
ng=34;gw=(gx1-gx0)/ng
for i in range(ng):
    x=gx0+gw*(i+.5);box(x,42.2,2.3,gw*.82,1.2,4.2,GAR);box(x+gw/2,38,4.8,.8,9,9.4,CONC)
box((gx0+gx1)/2,37.6,5.5,gx1-gx0,8.8,.5,CONC);box((gx0+gx1)/2,33.2,5.5,gx1-gx0,.12,.7,STRIPL)
box((gx0+gx1)/2,41.6,7.6,gx1-gx0,1,2.6,GLASS);box((gx0+gx1)/2,33.4,10.1,gx1-gx0,.12,.18,STRIPL)
for x in(gx1+16,): box(x,46,16,18,18,32,DARK);box(x,36.8,26,17,.3,5,GLASS);box(x,36.8,18,17,.3,3,GLASS);box(x,46,33,20,20,1,CONC)
B=Batch()
for r in range(3):
    for i in range(44):
        if rng.random()<.86:
            col=[(.6,.6,.62),(.05,.06,.08),(.28,.03,.03),(.03,.07,.2),(.35,.36,.38),(.5,.42,.3)][rng.integers(6)];B.box((gx0+8+i*15.5,82+r*24,2.2),(5,15,4.2),(1,0),(0,1),col)
B.done('trucks',TRUCK,True)
for i in range(30): box(gx0+12+i*23,71,5,.5,.5,.5,WARM)
# start gantry; the lamps are separate so they can be lit alone
gy=11.3
for y in(-gy,gy): box(sx-14,y,4.6,.55,.55,9.4,DARK);box(sx-15.4,y,4.6,.4,.4,9.4,DARK);[box(sx-14.7,y,zz,1.5,.12,.12,DARK) for zz in range(1,9)]
box(sx-14,0,8.9,1.4,2*gy+1.1,1.5,BOARD);
LAMP=mat('lamp',(.004,.001,.001),.5,emit=(1,.012,.006),power=0,spec=.05)
lamps=[]
for i in range(5):
    y=(i-2)*2.5;box(sx-13.2,y,6.7,.7,1.75,3.6,BOARD)
    for z in(5.8,7.4):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.62,depth=.22,location=(sx-12.8,y,z),rotation=(0,math.pi/2,0));o=bpy.context.object;o.data.materials.append(LAMP);lamps.append((sx-12.7,y,z));bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.72,depth=.2,end_fill_type='NOTHING',location=(sx-12.66,y,z),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(DARK)
# ---------- stands
CR=Batch();FL=Batch();SD=Batch();RF=Batch();SL=Batch();ST_=Batch()
PAL=[(.20,.20,.21),(.03,.034,.045),(.13,.02,.02),(.025,.045,.11),(.16,.145,.12),(.075,.08,.085),(.14,.08,.03),(.04,.04,.045)]
def stand(c,ax,ay,L,rows=20,roof=True): # ay points away from the track
    c=np.array(c,float);ax=np.array(ax,float);ay=np.array(ay,float)
    for r in range(rows):
        z=1.6+r*.62;p=c+ay*(r*.95);SD.box((*p,z/2),(L,.97,z),ax,ay)
        for j in range(int(L/.72)):
            u=-L/2+.4+j*.72
            if rng.random()<.8 and (u%26)>1.6:
                w=p+ax*(u+rng.normal(0,.07))+ay*rng.normal(0,.1);hh=rng.uniform(.62,.95) if rng.random()<.72 else rng.uniform(1.2,1.45);CR.box((*w,z+hh/2),(rng.uniform(.38,.52),.36,hh),ax,ay,PAL[rng.integers(8)]);CR.box((*w,z+hh+.13),(.2,.22,.26),ax,ay,(.24,.16,.12) if rng.random()<.6 else PAL[rng.integers(8)])
                if rng.random()<.012: FL.box((*(w-ay*.3),z+1.2),(.13,.13,.13),ax,ay)
    D=rows*.95;H=1.6+rows*.62
    if roof:
        RF.box((*(c+ay*(D*.62)),H+5.5),(L+4,D*.95,.5),ax,ay);SL.box((*(c+ay*(D*.62-D*.46)),H+5.1),(L,.35,.25),ax,ay)
        for u in np.arange(-L/2+4,L/2,24): ST_.box((*(c+ax*u+ay*(D+.5)),(H+6)/2),(.7,.7,H+6),ax,ay)
for x in(330,195,60,-75,-210,-345): stand((x,-21),(1,0),(0,-1),126,26)
def by(i,side,off,L,rows=16,roof=False): i%=N;stand(q[i]+n[i]*side*off,d[i],n[i]*side,L,rows,roof)
def mid(t): a,b,s=T[t-1];return (a+b)//2,-s
for t,L,off in((1,90,58),(4,120,60),(7,80,56),(9,130,60),(11,80,56),(14,110,60),(12,90,58),(16,110,62)): i,s=mid(t);by(i,s,off,L)
CR.done('crowd',CROWD,True);FL.done('flash',FLASH);SD.done('stands',CONC);RF.done('roof',DARK);SL.done('sl',STRIPL);ST_.done('posts',STEEL)
# ---------- barriers, fence, floodlights
BA=Batch();PO=Batch();HE=Batch()
def wid(i,side):
    w=20
    for a,b,s in T:
        if -s==side:
            for sh in(-N,0,N):
                if a-18<=i+sh<=b+34: w=max(w,W+6+(30 if (b-a)*ST>70 else 22)*bump(i+sh,a,b,18,34))
    return w
for side in(-1,1):
    for i in range(0,N,3):
        p=q[i]
        if abs(p[1])<3 and -600<p[0]<770 and side==-1: continue
        if abs(p[1])<3 and -430<p[0]<420 and side==1: o=14
        else: o=wid(i,side)
        e=pt(i,side*o);e2=pt(i+3,side*(14 if o==14 else wid((i+3)%N,side)));v=np.array(e2)-np.array(e);L=np.hypot(v[0],v[1])
        if L<14: ax=v[:2]/L;BA.box(((e[0]+e2[0])/2,(e[1]+e2[1])/2,.6),(L,.25,1.1),ax,(-ax[1],ax[0]))
BA.done('armco',STEEL)
step=int(62/ST);lights=[]
for j,i in enumerate(range(0,N,step)):
    p=q[i];ms=abs(p[1])<3 and -600<p[0]<770
    side=1 if ms else (1 if j%2 else -1);o=16.5 if ms else wid(i,side)+3
    lights.append((i,side,o))
for i,side,o in lights:
    x,y,_=pt(i,side*o);H=24;PO.box((x,y,H/2),(.5,.5,H),d[i],n[i])
    HE.box((x-n[i,0]*side*1.0,y-n[i,1]*side*1.0,H+.2),(3.6,.7,1.1),d[i],n[i])
    l=bpy.data.lights.new('s','SPOT');l.energy=62000;l.spot_size=math.radians(118);l.spot_blend=.9;l.color=(.90,.95,1);l.shadow_soft_size=1.0
    o_=bpy.data.objects.new('s',l);S.collection.objects.link(o_);o_.location=(x-n[i,0]*side*1.6,y-n[i,1]*side*1.6,H)
    import mathutils
    tgt=mathutils.Vector(pt(i,-side*2));o_.rotation_euler=(tgt-o_.location).to_track_quat('-Z','Y').to_euler()
PO.done('poles',STEEL);HE.done('heads',HEAD)
# ---------- trees, roads, far lights
def far(x,y): return np.min((q[:,0]-x)**2+(q[:,1]-y)**2)**.5
tm=[]
for s_ in range(3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;vs=np.array([v.co[:] for v in o.data.vertices]);r=1+.35*np.sin(vs@rng.normal(size=(3,))*4)*.5+rng.normal(0,.13,len(vs));
    for v,k_ in zip(o.data.vertices,r): v.co=v.co*k_
    o.data.materials.append(TREE);o.hide_render=True;tm.append(o.data)
cl=[(rng.uniform(-1500,1650),rng.uniform(-650,1500)) for _ in range(330)];cnt=0
for cx,cy in cl:
    for _ in range(rng.integers(8,34)):
        x,y=cx+rng.normal(0,42),cy+rng.normal(0,34)
        if far(x,y)<72 or (-380<x<480 and -90<y<175): continue
        o=bpy.data.objects.new('t',tm[rng.integers(3)]);S.collection.objects.link(o);h=rng.uniform(4,8.5);o.location=(x,y,h*.7);o.scale=(h*.72,h*.72,h);o.rotation_euler=(0,0,rng.uniform(0,6));cnt+=1
def road(P,w=4):
    v=[]
    for i,(x,y) in enumerate(P):
        a=np.array(P[max(0,i-1)]);b=np.array(P[min(len(P)-1,i+1)]);t=(b-a)/np.linalg.norm(b-a);v+=[(x-t[1]*w,y+t[0]*w,-.2),(x+t[1]*w,y-t[0]*w,-.2)]
    mesh('road',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],RUN)
    HB=Batch()
    for x,y in P[::3]: HB.box((x,y,7),(.9,.9,.5),(1,0),(0,1))
    HB.done('rl',WARM)
t_=np.linspace(0,1,60);road([(-1500+3000*t,-330-90*math.sin(t*3)) for t in t_]);road([(80+60*math.sin(t*4),150+130*t) for t in t_[:40]]);road([(-1300+2900*t,980+120*math.sin(t*5)) for t in t_])
CT=Batch()
for _ in range(0):
    x,y=rng.uniform(-5200,5200),rng.uniform(1700,5400);CT.box((x,y,rng.uniform(3,14)),(2.6,2.6,1.6),(1,0),(0,1))
CT.done('town',WARM)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.032,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
# ---------- cameras and render
def cam(loc,tgt,lens=35,ortho=None):
    import mathutils
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(mathutils.Vector(tgt)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.clip_end=20000;c.clip_start=.2
    if ortho: c.type='ORTHO';c.ortho_scale=ortho
    S.camera=o;return o
def render(path,w,h,spp,scale=1):
    r=S.render;r.engine='CYCLES';r.resolution_x=int(w*scale);r.resolution_y=int(h*scale);r.resolution_percentage=100
    S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=3;S.cycles.use_light_tree=True;S.cycles.use_adaptive_sampling=True;S.cycles.sample_clamp_indirect=4
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='OPEN_EXR' if path.endswith('exr') else 'PNG';r.filepath=path;bpy.ops.render.render(write_still=True)
def project(P,w,h):
    from bpy_extras.object_utils import world_to_camera_view as W2
    import mathutils
    S.render.resolution_x=w;S.render.resolution_y=h;bpy.context.view_layer.update()
    return [[round(c.x*w,1),round((1-c.y)*h,1)] for c in (W2(S,S.camera,mathutils.Vector((*map(float,p[:2]),float(p[2]) if len(p)>2 else 0))) for p in P)]
def ambient(w_,moon):
    w.node_tree.nodes['Background'].inputs[1].default_value=w_
    if moon:
        l=bpy.data.lights.new('m','SUN');l.energy=moon;l.color=(.55,.70,1);l.angle=.05;o=bpy.data.objects.new('m',l);S.collection.objects.link(o);o.rotation_euler=(math.radians(52),0,math.radians(38))
print('built',len(T),'turns',cnt,'trees',len(lights),'lights')
