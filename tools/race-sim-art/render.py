import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.makedirs(HERE+'/out',exist_ok=True)
import sys;exec(open(HERE+'/scene.py').read())
which,scale,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
wh=(2560,1600)
if which=='air': (cam((75,-900,1130),(58,215,0),33) if len(sys.argv)<5 else cam((-735,-1010,840),(18,178,0),29));ambient(2.2,.8);S.view_settings.exposure=1.35;wh=(2700,1800)
if which in('grid','red'):
    c=cam((sx+34,-1.7,1.15),(sx-14,.1,5.6),44);c.data.dof.use_dof=True;c.data.dof.focus_distance=46;c.data.dof.aperture_fstop=.32;ambient(.7,0);S.view_settings.exposure=-.3
if which=='red':
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=True
    for m in bpy.data.materials:
        b=m.node_tree.nodes.get('Principled BSDF')
        if b: b.inputs['Emission Strength'].default_value=0
    w.node_tree.nodes['Background'].inputs[1].default_value=0
    
    nt=LAMP.node_tree;lp=nt.nodes.new('ShaderNodeLightPath');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=85;mr.inputs['To Max'].default_value=1.3;nt.links.new(lp.outputs['Is Camera Ray'],mr.inputs['Value']);nt.links.new(mr.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Strength']);S.cycles.sample_clamp_indirect=0
if which=='zoom': cam((330,300,420),(330,400,0),40);ambient(2.2,.8);S.view_settings.exposure=1.35
if which=='top': cam((60,285,900),(60,285,0),ortho=1960);ambient(2.2,.8);S.view_settings.exposure=1.5;wh=(2600,1100)

if which in('air','top','zoom'):
    for x in TAR.node_tree.nodes:
        if x.type=='MAP_RANGE': x.inputs['To Min'].default_value=.45;x.inputs['To Max'].default_value=.62
if which in('air','top'): json.dump({'line':project([tuple(p) for p in q[::3]],*wh),'turns':project([(q[(a+b)//2%N]+n[(a+b)//2%N]*-s_*(48 if which=='top' else 52)) for a,b,s_ in T],*wh),'at':[round(((a+b)//2%N)/N,4) for a,b,s_ in T],'inn':project([(q[(a+b)//2%N]+n[(a+b)//2%N]*s_*42) for a,b,s_ in T],*wh),'size':wh},open(f'{HERE}/out/{which}.json','w'))
if which=='grid': json.dump(project(lamps,*wh),open(HERE+'/out/lamps.json','w'))
import time;t=time.time();render(f'{HERE}/out/{which}{"2" if len(sys.argv)>4 else ""}.png',*wh,spp,scale);print('took',time.time()-t)
