"""Two more pictures of the circuit, and its shape as numbers. python wide.py wide 1 32 makes the picture on the simulator's screen and out/world.json,
which drive.js uses as world.js. python wide.py cal 1 30 makes the one for the app's Season page (v4/img/circuit.webp)."""
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.makedirs(HERE+'/out',exist_ok=True);sys.path.insert(0,HERE)
which,scale,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
exec(open(HERE+'/scene.py').read())
for x in TAR.node_tree.nodes:
    if x.type=='MAP_RANGE': x.inputs['To Min'].default_value=.45;x.inputs['To Max'].default_value=.62
ambient(2.2,.8);S.view_settings.exposure=1.4
if which=='wide': cam((40,-1250,1150),(62,215,0),25);wh=(3600,900)
if which=='cal': cam((14,285,900),(14,285,0),ortho=2900);wh=(2700,1500);S.view_settings.exposure=1.0
P=[tuple(p) for p in q[::3]]
json.dump({'line':project(P,*wh),'turns':project([(q[(a+b)//2%N]+n[(a+b)//2%N]*-s_*48) for a,b,s_ in T],*wh),'size':wh},open(HERE+f'/out/{which}.json','w'))
if which=='wide':
    json.dump({'q':[[round(float(a),2),round(float(b),2)] for a,b in q],'k':[round(float(x),5) for x in k],'turns':T,'line':[round(float(x),2) for x in line],'lamps':[[round(float(c),1) for c in pt(i,side*o)[:2]]+[i,side] for i,side,o in lights],'W':W,'grav':[[round(wid(i,-1),1),round(wid(i,1),1)] for i in range(N)]},open(HERE+'/out/world.json','w'))
render(HERE+f'/out/{which}.png',*wh,spp,scale)
