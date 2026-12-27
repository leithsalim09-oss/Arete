"""The result picture: a little light bloom, then webp. python finish_post.py finish.png out.webp"""
import sys
from PIL import Image,ImageFilter,ImageChops
a=Image.open(sys.argv[1]).convert('RGB');s=a.resize((a.width//4,a.height//4)).point(lambda v:max(0,v-120)*1.9)
for r,k in((6,.45),(34,.55)): a=ImageChops.screen(a,s.filter(ImageFilter.GaussianBlur(r)).resize(a.size,Image.BICUBIC).point(lambda v,k=k:v*k))
a.save(sys.argv[2],quality=84,method=6)
