"""The car on the wet straight, for the result page. python finish.py x 1 56, then finish_post.py. Metres. x right, y forward, z up."""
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
OLD=set()
# the car: nose forward, a driver in the seat, wide side bodies and the rear tyres
bz=.98;HEL=mat('helmet',(.80,.82,.84),.16,coat=1);HEL2=mat('helmet2',(.62,.02,.025),.16,coat=1);VIS=mat('visor',(.01,.01,.012),.06,coat=1);SUIT=mat('suit',(.045,.047,.053),.8);GLOVE=mat('glove',(.5,.5,.52),.7);TYRE=mat('tyre',(.018,.018,.019),.62);RIM=mat('rim',(.10,.105,.115),.3,metal=1);REDL=mat('redl',(1,1,1),e=(1,.05,.03),p=14);SCR=mat('scr',(0,0,0),e=(.55,.85,1),p=5)
loft([(2.75,.07,bz-.20,.04),(2.3,.09,bz-.12,.055),(1.7,.11,bz-.02,.07),(1.2,.17,bz+.02,.12),(.8,.235,bz+.05,.17),(.55,.29,bz+.06,.20),(.2,.345,bz+.05,.225),(-.25,.365,bz+.03,.225),(-.60,.34,bz+.01,.20),(-.95,.25,bz-.02,.16),(-1.5,.17,bz-.05,.12),(-2.0,.10,bz-.08,.09)],CARBR,p=3)
for s in(-1,1):
    # side body, sloping down to the back
    loft([(.55,.10,bz-.02,.12),(.40,.20,bz-.01,.16),(.0,.24,bz-.02,.17),(-.45,.21,bz-.06,.13),(-.9,.13,bz-.12,.08),(-1.4,.07,bz-.14,.05),(-1.9,.03,bz-.16,.03)],CARBR,p=3.2).location=(s*.52,0,0)
    tube([(s*.52,.62,bz+.10),(s*.60,.40,bz+.155),(s*.62,0,bz+.16),(s*.58,-.45,bz+.08),(s*.46,-.9,bz-.03)],.0045,CY)
    tube([(s*.21,.56,bz+.24),(s*.285,.35,bz+.27),(s*.315,.05,bz+.285),(s*.31,-.3,bz+.29),(s*.24,-.50,bz+.27)],.035,CARBR)
    # tyre, rim, a thin ring of light and the arm that holds it
    W0=(s*.86,-1.74,bz-.10);cyl(W0,.345,.34,TYRE,(0,math.pi/2,0),n=128,b=.045);cyl((W0[0]+s*.150,W0[1],W0[2]),.215,.06,RIM,(0,math.pi/2,0),n=64,b=.01)
    for dx in(-.10,0,.10): tube([(W0[0]+dx,W0[1]+.3455*math.cos(t),W0[2]+.3455*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]],.0025,mat('groove',(.004,.004,.004),.9),True)
    for z in(-.12,.02): tube([(s*.18,-1.67,bz+z),(s*.72,-1.72,bz+z-.03)],.014,CARBR)
    tube([(s*.16,-1.44,bz+.02),(s*.72,-1.70,bz-.04)],.012,CARBR)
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
box((0,-2.14,bz-.03),(.07,.03,.12),REDL,b=.006);box((0,-.55,bz-.235),(1.35,3.2,.03),CARBR,b=.01)
for s in(-1,1): box((s*.47,-2.18,bz+.26),(.018,.42,.44),CARBR,b=.006);tube([(s*.482,-2.375,bz+.07),(s*.482,-2.375,bz+.45)],.0055,REDL)
for y,z,t,w0 in((-2.18,.40,-.16,.26),(-2.32,.46,-.55,.13)): box((0,y,bz+z),(.93,w0,.016),CARBR,(t,0,0),.005)
tube([(0,-1.95,bz+.0),(0,-2.10,bz+.22),(0,-2.19,bz+.39)],.014,CARBR)

for s in(-1,1):
    W1=(s*.80,1.72,bz-.115);cyl(W1,.33,.29,TYRE,(0,math.pi/2,0),n=128,b=.045);cyl((W1[0]+s*.125,W1[1],W1[2]),.21,.05,RIM,(0,math.pi/2,0),n=28,b=.01);cyl((W1[0]-s*.125,W1[1],W1[2]),.21,.05,RIM,(0,math.pi/2,0),n=28,b=.01)
    for z in(-.07,.05): tube([(s*.10,1.60,bz+z),(s*.66,1.70,bz+z-.05)],.012,CARBR)
    box((s*.93,2.72,bz-.27),(.02,.50,.20),CARBR,b=.006);tube([(s*.10,1.3,bz+.10),(s*.22,.7,bz+.16)],.004,CARBR)
for y,z,t in((2.80,-.33,.10),(2.66,-.29,.22),(2.54,-.24,.34)): box((0,y,bz+z),(1.84,.17,.014),CARBR,(-t,0,0),.004)
loft([(.0,.05,bz+.42,.05),(-.52,.12,bz+.50,.14),(-.75,.13,bz+.46,.17),(-1.2,.09,bz+.32,.18),(-1.7,.035,bz+.16,.16)],CARBR,p=2.4).location=(0,-.02,0)
box((0,-1.35,bz+.38),(.012,.85,.24),CARBR,(-.32,0,0),.003)


# ---------- the picture behind the result: the car parked on the wet straight under the floodlights
G=bz-.445;PAINT=mat('paint',(.42,.45,.49),.30,metal=.85,coat=1)
for o in S.collection.all_objects:
    if o.type=='MESH' and o.active_material==CARBR and len(o.data.vertices)>=200 and len(o.data.vertices)%48==0: o.data.materials[0]=PAINT
def tar():
    m=mat('road',(.017,.018,.021),.3,spec=.6);t=m.node_tree;L=t.links.new;N=t.nodes.new;b=t.nodes['Principled BSDF'];co=N('ShaderNodeTexCoord');a=N('ShaderNodeTexNoise');a.inputs['Scale'].default_value=.55;a.inputs['Detail'].default_value=5;L(co.outputs['Object'],a.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.60;r.inputs[3].default_value=.42;r.inputs[4].default_value=.05;L(a.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
    f=N('ShaderNodeTexVoronoi');f.inputs['Scale'].default_value=85;L(co.outputs['Object'],f.inputs['Vector']);u=N('ShaderNodeBump');u.inputs['Distance'].default_value=.004;L(f.outputs[0],u.inputs['Height']);q=N('ShaderNodeMapRange');q.inputs[1].default_value=.44;q.inputs[2].default_value=.60;q.inputs[3].default_value=.55;q.inputs[4].default_value=.02;L(a.outputs[0],q.inputs[0]);L(q.outputs[0],u.inputs['Strength']);L(u.outputs[0],b.inputs['Normal']);return m
mesh([(-60,-30,G),(60,-30,G),(60,420,G),(-60,420,G)],[(0,1,2,3)],tar(),False);LINE=mat('line',(.62,.62,.62),.5)
for a in(-7.6,8.8): mesh([(a,-20,G+.004),(a+.22,-20,G+.004),(a+.22,420,G+.004),(a,420,G+.004)],[(0,1,2,3)],LINE,False)
LAMP=mat('lamp',(1,1,1),e=(.86,.94,1),p=90);POLE=mat('pole',(.05,.052,.055),.5,metal=.6);WARM=mat('warm',(1,1,1),e=(1,.80,.55),p=.34);COOL=mat('cool',(1,1,1),e=(.8,.9,1),p=.5);DARK=mat('dark',(.02,.021,.025),.6);REDB=mat('redb',(.25,.012,.02),.4,e=(.7,.02,.03),p=.03);NAVB=mat('navb',(.02,.04,.12),.4,e=(.05,.1,.4),p=.02)
for k in range(13):
    y=16+k*24
    for a,h in((-15,12),(16.5,12)): box((a,y,G+h/2),(.2,.2,h),POLE);box((a-np.sign(a)*.8,y,G+h),(2.6,.14,.32),LAMP)
for k in range(40): box((-12.4,-8+k*9,G+.55),(.3,8.9,1.1),(REDB,DARK,NAVB,DARK)[k%4]);box((13.2,-8+k*9,G+.55),(.3,8.9,1.1),(DARK,NAVB,DARK,REDB)[k%4])
box((27,160,G+5),(12,340,10),DARK);box((21,160,G+10.1),(.3,340,.14),COOL)
for k in range(46):
    if rng.random()<.72: box((20.9,-4+k*7,G+7),(.1,6.4,1.5),WARM if rng.random()<.6 else COOL)
    if k%2: box((20.9,-4+k*7,G+2),(.1,10,3.0),COOL)
box((-26,160,G+9),(1,340,.16),COOL)
for r in range(8): box((-19-r*1.4,160,G+1.4+r*.95),(1.4,340,.95),DARK)
light('AREA',(-4.2,2.5,G+3.4),(0,-.6,G+.5),260,(.72,.86,1),.35,4);light('AREA',(4.6,1.5,G+3.6),(0,-.6,G+.5),300,(.80,.90,1),.35,4);light('AREA',(-1.5,-7,G+4.5),(0,-1,G+.5),70,(.8,.9,1),3,.6)
cam=(-2.55,-7.0,G+.86);camera(cam,(-1.12,0,G+1.02),38);C=S.camera.data;C.dof.use_dof=True;C.dof.focus_distance=(V(cam)-V((0,-1.6,G+.6))).length;C.dof.aperture_fstop=1.0;C.dof.aperture_blades=0
BG.inputs[0].default_value=(.006,.010,.02,1);BG.inputs[1].default_value=.6
render('finish.png',2560,1600,False,-.1)
