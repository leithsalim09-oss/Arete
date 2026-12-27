"""Cuts the glass out of the two mirrors in the cockpit picture, so the live drive shows through. python mirrors.py cockpit.png out.webp"""
import sys
from PIL import Image,ImageDraw,ImageChops
im=Image.open(sys.argv[1]).convert('RGBA');W,H=im.size;Z=4 # works in the band from y 800 to 1200
G=[(0,908),(340,901),(345,906),(345,990),(340,996),(0,1007)] # the left glass; the right one mirrors it
L=Image.new('L',(W,400),0)
for f in(lambda x:x,lambda x:W-x):
    t=Image.new('L',(W*Z,400*Z),0);ImageDraw.Draw(t).polygon([(f(x)*Z,(y-800)*Z) for x,y in G],fill=255);L=ImageChops.lighter(L,t.resize((W,400),Image.LANCZOS))
hole=Image.new('L',(W,H),0);hole.paste(L,(0,800));im.putalpha(ImageChops.subtract(im.getchannel('A'),hole));im.save(sys.argv[2],quality=86,method=6)
