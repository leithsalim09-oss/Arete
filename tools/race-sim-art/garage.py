"""One pit garage from the front, for the live drive. python garage.py x 1 64"""
import os;HERE=os.path.dirname(os.path.abspath(__file__));t=open(HERE+'/simulator.py').read();exec(t[:t.index('# ---------- the halo, shared')])
WALL=mat('w',(.55,.56,.58),.5);FLO=mat('f',(.12,.125,.135),.12,coat=.6);NAVY=mat('n',(.015,.03,.08),.35,coat=.5);RED=mat('r',(.35,.015,.02),.35,coat=.5);TY=mat('t',(.02,.02,.021),.7);SCR=mat('s',(0,0,0),e=(.3,.6,1),p=3);TUBE=mat('l',(1,1,1),e=(1,.97,.92),p=14)
# 11 m wide, 3.6 high, 9 deep
for c,s in(((0,9,1.8),(11,.1,3.6)),((-5.5,4.5,1.8),(.1,9,3.6)),((5.5,4.5,1.8),(.1,9,3.6))): box(c,s,WALL)
box((0,4.5,-.05),(11,9,.1),FLO);box((0,4.5,3.65),(11,9,.1),MATT);box((0,8.9,.55),(11,.1,1.1),NAVY)
for x in(-3.4,0,3.4): box((x,4.6,3.5),(.12,8,.05),TUBE)
for s in(-1,1):
    for k in range(4): box((s*5.05,1.6+k*1.7,.5),(.7,1.5,1.0),NAVY if k%2 else RED,b=.03);box((s*5.05,1.6+k*1.7,1.03),(.74,1.54,.05),STEEL,b=.01)
    for k in range(3):
        for j in range(3): cyl((s*(3.1+k*.80),8.2,.36+j*.42),.35,.38,TY,n=48,b=.05)
    for k in range(3): box((s*(1.2+k*.95),8.6,2.35),(.86,.05,.5),SCR,b=.01)
box((0,8.5,.55),(1.9,.6,1.1),MATT,b=.02)
SUIT=mat('su',(.03,.035,.05),.8);SK=mat('sk',(.45,.28,.2),.6);HE=mat('he',(.7,.7,.72),.2)
for x,y in((-2.2,2.6),(-1.5,4.8),(2.4,3.2),(1.4,6.6),(-2.9,6.8)):
    tube([(x-.1,y,.05),(x-.1,y,.5),(x-.06,y,.9)],.08,SUIT);tube([(x+.1,y,.05),(x+.1,y,.5),(x+.06,y,.9)],.08,SUIT);tube([(x,y,.85),(x,y,1.15),(x,y,1.45)],.17,SUIT);tube([(x-.2,y,1.42),(x-.29,y-.05,1.15),(x-.22,y-.2,.95)],.055,SUIT);tube([(x+.2,y,1.42),(x+.29,y-.05,1.15),(x+.22,y-.2,.95)],.055,SUIT)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(x,y,1.70));o=bpy.context.object;o.scale=(.85,1,1.1);link(o,HE)
camera((0,-9.3,1.7),(0,0,1.8),29);render('garage.png',1536,512,expo=-.3)
