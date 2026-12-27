"""Writes ../track.js and ../world.js from what render.py top and wide.py wide left in out/."""
import os,json
HERE=os.path.dirname(os.path.abspath(__file__));L=lambda k:json.load(open(f'{HERE}/out/{k}.json'));R=lambda l:[[round(a,1),round(b,1)] for a,b in l]
t,w,m=L('top'),L('wide'),L('world');W,H=w['size']
o={'top':{'size':t['size'],'line':R(t['line']),'turns':R(t['turns'])},'wide':[[round(x/W,4),round(y/H,4)] for x,y in w['line']]}
open(HERE+'/../track.js','w').write('/* Written by art/export.py. top: the centre line and turn numbers on img/top.webp, in pixels. wide: the centre line on img/wide.webp, as shares of its size. */\nwindow.TRACK='+json.dumps(o,separators=(',',':'))+';\n')
f=lambda l,d=1:[round(x,d) for p in l for x in p]
o={'q':f(m['q']),'line':[round(x,1) for x in m['line']],'turns':m['turns'],'lamps':[x for l in m['lamps'] for x in l],'grav':[x for g in m['grav'] for x in g],'W':m['W']}
open(HERE+'/../world.js','w').write('/* Written by art/export.py. The circuit in metres. q: centre line x,y; line: racing line; lamps: x,y,index,side; grav: width beside the track, right then left. */\nexport default '+json.dumps(o,separators=(',',':'))+';\n')
