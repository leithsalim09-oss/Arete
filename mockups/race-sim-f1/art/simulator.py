"""The simulator: the room seen from behind the rig, and the view from the seat. python simulator.py cockpit|wheel|room|rig 1 64. Metres. x right, y forward, z up."""
import bpy,os,sys,math,json,numpy as np,mathutils
HERE=os.path.dirname(os.path.abspath(__file__));OUT=HERE+'/out/';os.makedirs(OUT,exist_ok=True)
V=mathutils.Vector;which,scale,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;rng=np.random.default_rng(2)
def mat(n,c=(.02,.021,.023),r=.4,spec=.5,e=None,p=0,coat=0,metal=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12;I['Metallic'].default_value=metal
    if e: I['Emission Color'].default_value=(*e,1);I['Emission Strength'].default_value=p
    return m
def carbon(n,sc):
    m=mat(n,r=.38,coat=.7);t=m.node_tree;L=t.links.new;g=t.nodes.new('ShaderNodeTexCoord');c=t.nodes.new('ShaderNodeTexChecker');c.inputs['Scale'].default_value=sc;c.inputs['Color1'].default_value=(.010,.011,.012,1);c.inputs['Color2'].default_value=(.030,.031,.034,1);L(g.outputs['Object'],c.inputs['Vector']);L(c.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);return m
CARB=carbon('carbon',420);CARBR=carbon('carbonr',120);MATT=mat('matt',(.012,.013,.014),.75);PAD=mat('pad',(.012,.012,.013),.95,spec=.15);GRIP=mat('grip',(.016,.016,.018),.85);STEEL=mat('steel',(.35,.36,.38),.3,metal=1);DISP=mat('disp',(.002,.002,.003),.12);LEDO=mat('ledoff',(.03,.03,.035),.2)
CY=mat('cyan',(1,1,1),e=(.42,.78,1),p=9);WHT=mat('wht',(1,1,1),e=(.8,.9,1),p=7)
def link(o,m,smooth=True):
    if o.name not in S.collection.objects: S.collection.objects.link(o)
    o.data.materials.clear();o.data.materials.append(m)
    if smooth and o.type=='MESH': o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return o
def mesh(v,f,m,smooth=True):
    me=bpy.data.meshes.new('m');me.from_pydata([tuple(map(float,p)) for p in v],[],f);return link(bpy.data.objects.new('m',me),m,smooth)
def tube(P,r,m,closed=False,res=6):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1)
    for p,q in zip(s.points,P): p.co=(*q,1)
    s.use_endpoint_u=not closed;s.use_cyclic_u=closed;s.order_u=4;s.resolution_u=16;o=bpy.data.objects.new('t',c);S.collection.objects.link(o);c.materials.append(m);return o
def bev(o,w,seg=4):
    b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=seg;b.limit_method='ANGLE';return o
def box(c,s,m,rot=(0,0,0),b=0):
    x,y,z=[k/2 for k in s];v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)];o=mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False);o.location=c;o.rotation_euler=rot
    if b: bev(o,b)
    return o
def cyl(c,r,d,m,rot=(0,0,0),n=40,b=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=r,depth=d,location=c,rotation=rot);o=bpy.context.object;link(o,m,False)
    if b: bev(o,b,3)
    return o
def loft(sec,m,n=48,p=2.6,cap=True): # sec: (y, half width, z centre, half height)
    v=[];f=[]
    for y,w,zc,h in sec:
        for i in range(n):
            a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);v.append((w*abs(c)**(2/p)*np.sign(c),y,zc+h*abs(s)**(2/p)*np.sign(s)))
    for j in range(len(sec)-1):
        for i in range(n): k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if cap: f+= [tuple(range(n)),tuple(range((len(sec)-1)*n,len(sec)*n))]
    o=mesh(v,f,m);o.data.polygons[-1].use_smooth=False;o.data.polygons[-2].use_smooth=False;return o
def light(kind,loc,tgt,e,col=(1,1,1),size=1,size_y=None):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=col
    if kind=='AREA': l.shape='RECTANGLE';l.size=size;l.size_y=size_y or size
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,tgt,lens,roll=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_start=.02;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o
def proj(P,w,h):
    from bpy_extras.object_utils import world_to_camera_view as W2
    S.render.resolution_x=w;S.render.resolution_y=h;bpy.context.view_layer.update();return [[round(c.x*100,3),round((1-c.y)*100,3)] for c in (W2(S,S.camera,V(p)) for p in P)]
def render(name,w,h,transparent=False,expo=0):
    r=S.render;r.engine='CYCLES';r.resolution_x=int(w*scale);r.resolution_y=int(h*scale);S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.02;S.cycles.sample_clamp_indirect=5
    r.film_transparent=transparent;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=expo;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA' if transparent else 'RGB';r.filepath=OUT+name;bpy.ops.render.render(write_still=True)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;BG=w.node_tree.nodes['Background'];BG.inputs[0].default_value=(.01,.015,.025,1);BG.inputs[1].default_value=.5
# ---------- the halo, shared
def halo(o=(0,0,0),m=CARB,thin=1,pil=None):
    ox,oy,oz=o;P=[(-.33,-.42,-.10),(-.335,-.2,.03),(-.33,.0,.105),(-.29,.28,.135),(-.19,.50,.14),(0,.60,.14),(.19,.50,.14),(.29,.28,.135),(.33,0,.105),(.335,-.2,.03),(.33,-.42,-.10)]
    tube([(a+ox,b+oy,c+oz) for a,b,c in P],.026*thin,m);tube([(ox,oy+.565,oz+.13),(ox,oy+.60,oz+.05),(ox,oy+.68,oz-.07),(ox,oy+.78,oz-.17)],.013*thin,pil or m)
# ---------- the steering wheel, facing the driver. local: x right, z up, y away from the driver
def wheel(c,tilt,sc=1):
    root=bpy.data.objects.new('w',None);S.collection.objects.link(root);root.location=c;root.rotation_euler=(tilt,0,0);root.scale=(sc,)*3;L=[]
    def add(o): o.parent=root;L.append(o);return o
    # body: a rounded plate cut in at the sides
    prof=[(-.135,.052),(-.118,.076),(-.06,.080),(0,.082),(.06,.080),(.118,.076),(.135,.052),(.128,.012),(.122,-.03),(.105,-.066),(.06,-.078),(0,-.080),(-.06,-.078),(-.105,-.066),(-.122,-.03),(-.128,.012)]
    n=len(prof);v=[(x,-.012,z) for x,z in prof]+[(x,.018,z) for x,z in prof];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    add(bev(mesh(v,f,CARB,False),.006,4))
    for s in(-1,1): add(tube([(s*.10,.004,.072),(s*.128,.002,.068),(s*.150,-.004,.050),(s*.158,-.008,.01),(s*.150,-.008,-.035),(s*.132,-.004,-.066),(s*.108,.002,-.074),(s*.085,.004,-.068)],.0165,GRIP))
    add(box((0,-.0135,.018),(.122,.006,.074),MATT,b=.003));add(box((0,-.0170,.018),(.112,.002,.064),DISP,b=.0008))
    for i in range(15): add(cyl(((i-7)*.0105,-.0150,.0672),.0037,.006,LEDO,(math.pi/2,0,0),20))
    K=[((-.098,.052),(.75,.05,.04)),((-.098,.022),(.9,.55,.03)),((-.082,-.006),(.08,.3,.8)),((.098,.052),(.05,.55,.2)),((.098,.022),(.8,.8,.82)),((.082,-.006),(.75,.05,.04)),((-.10,-.022),(.8,.8,.82)),((.10,-.022),(.9,.55,.03))]
    for (x,z),co in K:
        add(cyl((x,-.016,z),.0088,.008,MATT,(math.pi/2,0,0),32,.001));add(cyl((x,-.0215,z),.0062,.008,mat('b',co,.45),(math.pi/2,0,0),32,.0012))
    for x,z in((-.052,-.046),(0,-.050),(.052,-.046)):
        add(cyl((x,-.017,z),.0165,.006,MATT,(math.pi/2,0,0),40,.001));add(cyl((x,-.024,z),.0115,.014,CARB,(math.pi/2,0,0),14,.0012));add(box((x,-.0318,z+.006),(.0016,.001,.009),mat('mk',(.9,.9,.9),.5)))
    for s in(-1,1): add(box((s*.085,.030,.02),(.07,.004,.05),CARB,b=.002))
    add(cyl((0,.09,0),.026,.15,STEEL,(math.pi/2,0,0)))
    bpy.context.view_layer.update();M=root.matrix_world;return M
if which in('cockpit','wheel'):
    HALF=mat('pillar',(.012,.013,.014),.5);t=HALF.node_tree;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.24;t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(t.nodes['Principled BSDF'].outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0])
    C0=set(S.collection.objects)
    halo((0,.02,.075),CARBR,1,HALF)
    A0=set(S.collection.objects);M=wheel((0,.50,-.222),math.radians(-20));WH=set(S.collection.objects)-A0
    mesh([(-.30,.62,-.245),(.30,.62,-.245),(.40,.60,-.9),(-.40,.60,-.9)],[(0,1,2,3)],mat('well',(.004,.0045,.005),.9),False)
    for s in(-1,1): mesh([(s*.33,.72,-.19),(s*.36,-.3,-.14),(s*.36,-.3,-.9),(s*.33,.72,-.9)],[(0,1,2,3)],mat('side',(.008,.009,.010),.8),False)
    # the tub: top of the nose, dash hood, padded sides
    v=[];f=[];ys=np.linspace(.60,2.0,24);n=25
    for y in ys:
        k=(y-.6)/1.4;hw=.27*(1-k)+.10*k;z0=-.165-.10*k**1.4
        for i in range(n): a=-1+2*i/(n-1);v.append((hw*a*1.05,y,z0-.13*abs(a)**3.2+.018*math.exp(-(a/.25)**2)*(1-k)))
    for j in range(len(ys)-1):
        for i in range(n-1): f.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    mesh(v,f,CARB)
    tube([(-.27,.58,-.215),(-.2,.625,-.178),(0,.64,-.160),(.2,.625,-.178),(.27,.58,-.215)],.020,MATT)
    for s in(-1,1):
        tube([(s*.27,.60,-.225),(s*.305,.42,-.175),(s*.33,.15,-.135),(s*.34,-.2,-.11)],.042,CARB);tube([(s*.283,.585,-.185),(s*.315,.41,-.133),(s*.342,.14,-.092)],.0022,CY)
        box((s*.47,.62,-.105),(.15,.045,.062),CARB,(0,0,s*-.22),.016);box((s*.466,.595,-.105),(.128,.004,.044),mat('mir',(.02,.03,.045),.06,spec=1),(0,0,s*-.22),.004);tube([(s*.33,.60,-.19),(s*.40,.62,-.15),(s*.44,.63,-.12)],.007,CARB)
    light('AREA',(0,4,1.0),(0,0,-.2),46,(.62,.80,1),6,2.2);light('AREA',(0,-.35,1.5),(0,.5,-.2),13,(.80,.89,1),1.2,.4);light('AREA',(-1.9,.2,.3),(0,.5,-.2),9,(.45,.72,1),.4,1.6);light('AREA',(1.9,.2,.3),(0,.5,-.2),9,(.45,.72,1),.4,1.6)
    camera((0,-.03,0),(0,1,-.065),21)
    for o in C0|set(S.collection.objects):
        if o.type in('MESH','CURVE') and ((o in WH)!=(which=='wheel')): o.visible_camera=False
    D=[M@V((x,-.018,z)) for x,z in((-.056,.050),(.056,.050),(.056,-.014),(-.056,-.014))];LD=[M@V(((i-7)*.0105,-.018,.0672)) for i in range(15)]
    json.dump({'disp':proj(D,2560,1600),'led':proj(LD,2560,1600),'hub':proj([M@V((0,-.018,0))],2560,1600)[0],'lens':21,'pitch':math.degrees(math.atan(.065/1.03))},open(OUT+'cockpit.json','w'));render(which+'.png',2560,1600,True,.35)
if which in('room','rig'):
    R,ARC,Z0,Z1=5.2,math.radians(168),.34,3.30
    def arc(z,r=R,a0=-ARC/2,a1=ARC/2,n=96): return [(r*math.sin(a0+(a1-a0)*i/n),r*math.cos(a0+(a1-a0)*i/n),z) for i in range(n+1)]
    ez=.62
    if which=='room':
        A,B=arc(Z0),arc(Z1);n=len(A);me=bpy.data.meshes.new('s');me.from_pydata(A+B,[],[(i,i+1,i+1+n,i+n) for i in range(n-1)]);uv=me.uv_layers.new(name='u')
        for p in me.polygons:
            for li in p.loop_indices: k=me.loops[li].vertex_index;uv.data[li].uv=((k%n)/(n-1),k//n)
        m=mat('screen',(0,0,0),1,0);t=m.node_tree;im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(OUT+'wide.png');b=t.nodes['Principled BSDF'];t.links.new(im.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=3.2;o=bpy.data.objects.new('s',me);S.collection.objects.link(o);me.materials.append(m)
        # frame, light line and the shell behind
        for z,r in((Z0-.03,.035),(Z1+.03,.035)): tube(arc(z,R-.01,n=40),r,MATT)
        for i in(0,-1): x,y,_=arc(0)[i];tube([(x,y,Z0),(x,y,(Z0+Z1)/2),(x,y,Z1),(x,y,Z1+.02)],.035,MATT)
        tube(arc(Z1+.13,R-.12,n=40),.008,WHT);tube(arc(Z0-.18,R-.04,n=40),.008,CY)
        wall=mat('wall',(.018,.020,.024),.7);FL=mat('floor',(.010,.011,.013),.16,spec=.6);nt=FL.node_tree;no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=7;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.10;mr.inputs['To Max'].default_value=.30;nt.links.new(no.outputs[0],mr.inputs['Value']);nt.links.new(mr.outputs[0],nt.nodes['Principled BSDF'].inputs['Roughness'])
        mesh([(-14,-12,0),(14,-12,0),(14,14,0),(-14,14,0)],[(0,1,2,3)],FL,False);mesh([(-14,-12,5.6),(14,-12,5.6),(14,14,5.6),(-14,14,5.6)],[(0,1,2,3)],wall,False)
        for x in np.arange(-9,9.1,1.8): box((x,1,5.45),(.10,18,.16),wall)
        box((0,13,2.8),(28,.2,5.7),mat('back',(.006,.007,.009),.9));box((0,6.3,3.75),(9,.1,.5),mat('back2',(.004,.0045,.005),1,0))
        for a in(-1,1):
            box((a*7.6,1,2.8),(.2,20,5.6),wall)
            for k in range(6): box((a*7.45,-7+k*2.6,2.6),(.06,2.35,4.9),mat('pan',(.026,.028,.033),.55),b=.02)
        # engineers' desks at the sides
        for a in(-1,1):
            box((a*4.35,-1.75,.74),(1.5,.7,.04),MATT,(0,0,a*.5),.01)
            for k in(-1,0,1):
                q=V((a*4.35,-1.6,1.12))+mathutils.Matrix.Rotation(a*.5,3,'Z')@V((k*.52,0,0));box(q,(.5,.03,.31),MATT,(0,0,a*.5-k*.12),.006)
            box((a*4.35,-1.75,.36),(1.3,.5,.7),MATT,(0,0,a*.5),.01)
    if which=='rig':
        A,B=arc(Z0),arc(Z1) # the screen still lights the rig, unseen
        light('AREA',(0,4.6,2.0),(0,0,1.1),150,(.62,.8,1),7,2.4);light('AREA',(-4.4,1.4,2.0),(0,0,1.1),70,(.62,.8,1),3,2.4);light('AREA',(4.4,1.4,2.0),(0,0,1.1),70,(.62,.8,1),3,2.4);light('AREA',(0,.4,4.8),(0,0,1),34,(.8,.9,1),2.6,.25)
    OLD=set(S.collection.objects)
    # motion platform
    cyl((0,0,.03),1.0,.06,MATT,n=80,b=.01);cyl((0,0,.72+ez-.62),.62,.05,STEEL if 0 else MATT,n=6,b=.01);tube([(1.02*math.cos(a),1.02*math.sin(a),.066) for a in np.linspace(0,2*math.pi,33)[:-1]],.005,CY,True)
    for i in range(6):
        a=math.pi/6+i*math.pi/3;s=1 if i%2 else -1;p0=V((.86*math.cos(a),.86*math.sin(a),.08));p1=V((.5*math.cos(a+s*.42),.5*math.sin(a+s*.42),.70));md=p0.lerp(p1,.55);tube([p0,p0.lerp(p1,.2),p0.lerp(p1,.4),md],.058,MATT);tube([p0.lerp(p1,.4),md,p0.lerp(p1,.8),p1],.026,STEEL)
    # the car: nose forward, a driver in the seat, wide side bodies and the rear tyres
    bz=.98;HEL=mat('helmet',(.80,.82,.84),.16,coat=1);HEL2=mat('helmet2',(.62,.02,.025),.16,coat=1);VIS=mat('visor',(.01,.01,.012),.06,coat=1);SUIT=mat('suit',(.045,.047,.053),.8);GLOVE=mat('glove',(.5,.5,.52),.7);TYRE=mat('tyre',(.018,.018,.019),.62);RIM=mat('rim',(.10,.105,.115),.3,metal=1);REDL=mat('redl',(1,1,1),e=(1,.05,.03),p=14);SCR=mat('scr',(0,0,0),e=(.55,.85,1),p=5)
    loft([(1.95,.075,bz-.04,.045),(1.7,.11,bz-.02,.07),(1.2,.17,bz+.02,.12),(.8,.235,bz+.05,.17),(.55,.29,bz+.06,.20),(.2,.345,bz+.05,.225),(-.25,.365,bz+.03,.225),(-.60,.34,bz+.01,.20),(-.95,.25,bz-.02,.16),(-1.35,.13,bz-.05,.11)],CARBR,p=3)
    for s in(-1,1):
        # side body, sloping down to the back
        loft([(.55,.10,bz-.02,.12),(.40,.20,bz-.01,.16),(.0,.24,bz-.02,.17),(-.45,.21,bz-.06,.13),(-.9,.13,bz-.12,.08),(-1.25,.05,bz-.15,.04)],CARBR,p=3.2).location=(s*.52,0,0)
        tube([(s*.52,.62,bz+.10),(s*.60,.40,bz+.155),(s*.62,0,bz+.16),(s*.58,-.45,bz+.08),(s*.46,-.9,bz-.03)],.0045,CY)
        tube([(s*.21,.56,bz+.24),(s*.285,.35,bz+.27),(s*.315,.05,bz+.285),(s*.31,-.3,bz+.29),(s*.24,-.50,bz+.27)],.035,CARBR)
        # tyre, rim, a thin ring of light and the arm that holds it
        W0=(s*.86,-1.02,bz-.10);cyl(W0,.345,.34,TYRE,(0,math.pi/2,0),n=96,b=.045);cyl((W0[0]+s*.150,W0[1],W0[2]),.215,.06,RIM,(0,math.pi/2,0),n=64,b=.01)
        for dx in(-.10,0,.10): tube([(W0[0]+dx,W0[1]+.3455*math.cos(t),W0[2]+.3455*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]],.0025,mat('groove',(.004,.004,.004),.9),True)
        for z in(-.12,.02): tube([(s*.18,-.95,bz+z),(s*.72,-1.0,bz+z-.03)],.014,CARBR)
        tube([(s*.16,-.72,bz+.02),(s*.72,-.98,bz-.04)],.012,CARBR)
        # shoulders, arms, gloves on the wheel
        tube([(s*.05,-.36,bz+.24),(s*.17,-.34,bz+.235),(s*.255,-.22,bz+.17),(s*.265,-.02,bz+.10),(s*.225,.18,bz+.16),(s*.15,.36,bz+.26)],.066,SUIT)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=(s*.150,.385,bz+.275));o=bpy.context.object;o.scale=(.04,.052,.055);link(o,GLOVE)
        box((s*.52,.55,bz+.33),(.17,.05,.07),CARBR,(0,0,s*-.2),.02);box((s*.515,.52,bz+.33),(.145,.004,.05),mat('mirr',(.2,.25,.3),.03,metal=1),(0,0,s*-.2),.004);tube([(s*.3,.52,bz+.22),(s*.4,.55,bz+.28),(s*.46,.56,bz+.31)],.009,CARBR)
    mesh([(-.21,.5,bz+.262),(.21,.5,bz+.262),(.27,.05,bz+.268),(.22,-.45,bz+.268),(-.22,-.45,bz+.268),(-.27,.05,bz+.268)],[(0,1,2,3,4,5)],mat('hole',(.002,.002,.002),1,0),False)
    # low padded headrest round the helmet, open enough to see the driver
    tube([(-.20,-.16,bz+.27),(-.235,-.36,bz+.27),(-.15,-.50,bz+.27),(0,-.54,bz+.27),(.15,-.50,bz+.27),(.235,-.36,bz+.27),(.20,-.16,bz+.27)],.052,PAD)
    # the helmet: shell, a red band over the top, visor to the front, rear wing lip
    H=(0,-.27,bz+.45)
    def ball(r,m,sc=(1,1,1),loc=H,cut=None):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=r,location=loc);o=bpy.context.object;o.scale=sc;link(o,m)
        if cut:
            me=o.data;me.materials.append(cut[1])
            for p in me.polygons:
                if cut[0](p.center): p.material_index=1
        return o
    ball(.142,HEL,(.93,1.1,1.0),cut=(lambda c:abs(c.x)<.036 and c.z>-.09,HEL2));ball(.1425,HEL2,(.935,1.105,.10),(0,-.27,bz+.385))
    ball(.05,PAD,(1.6,1.2,1),(0,-.27,bz+.31))
    halo((0,-.05,bz+.42),CARBR,1);M=wheel((0,.42,bz+.27),math.radians(-20))
    o=box((0,-.0195,.018),(.108,.001,.060),SCR);o.matrix_world=M@o.matrix_basis
    # the back of the car: light, floor and wing
    box((0,-1.42,bz-.03),(.07,.03,.12),REDL,b=.006);box((0,-.35,bz-.21),(1.35,2.1,.03),CARBR,b=.01)
    for s in(-1,1): box((s*.47,-1.46,bz+.26),(.018,.42,.44),CARBR,b=.006);tube([(s*.482,-1.655,bz+.07),(s*.482,-1.655,bz+.45)],.0055,REDL)
    for y,z,t,w0 in((-1.46,.40,-.16,.26),(-1.60,.46,-.55,.13)): box((0,y,bz+z),(.93,w0,.016),CARBR,(t,0,0),.005)
    tube([(0,-1.30,bz+.02),(0,-1.42,bz+.22),(0,-1.47,bz+.39)],.014,CARBR)
    for o in set(S.collection.objects)-OLD:
        if o.parent is None: o.location.y+=.95
    if which=='rig':
        light('AREA',(-3.2,-1.6,3.4),(0,.3,1.2),60,(.72,.85,1),.5,2.6);light('AREA',(3.2,-1.6,3.4),(0,.3,1.2),60,(.72,.85,1),.5,2.6);light('AREA',(0,-2.4,4.6),(0,.2,1.2),36,(.9,.95,1),2.4,.5)
    camera((0,-4.55,2.02),(0,1.5,1.62),23)
    json.dump({'loc':[0,-4.55,2.02],'tgt':[0,1.5,1.62],'lens':23,'R':R,'arc':ARC,'z0':Z0,'z1':Z1,'wheel':proj([(0,.4,1.25)],2560,1600)[0]},open(OUT+'room.json','w'))
    render(which+'.png',2560,1600,which=='rig',.35)
