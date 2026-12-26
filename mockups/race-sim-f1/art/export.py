import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.makedirs(HERE+'/out',exist_ok=True)
import json
R=lambda l:[[round(a),round(b)] if False else [round(a,1),round(b,1)] for a,b in l]
o={}
for k in('air','top'):
    d=json.load(open(f'{HERE}/out/{k}.json'));o[k]={'size':d['size'],'line':R(d['line']),'turns':R(d['turns'])}
l=sorted(json.load(open(HERE+'/out/lamps.json')));xs=[l[2*i][0] for i in range(5)];g=(xs[1]-xs[0])/2
o['lampEdge']=[round((x+g)/2560*100,2) for x in xs]
s=o['air']['line'][0]
open(HERE+'/../track.js','w').write('// Written by art/export.py from the 3D circuit: the centre line of the track and the turn numbers, as they fall on img/air.webp and img/top.webp.\nwindow.TRACK='+json.dumps(o,separators=(',',':'))+';\n')
print(o['lampEdge'],s[0]/2700*100,s[1]/1800*100)
