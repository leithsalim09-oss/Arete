"""Closes the see-through gaps under the dash and trims two corners of the floor that show over the sides. python cockpit_fix.py cockpit.png"""
import sys,numpy as np
from PIL import Image
f=sys.argv[1];b=np.array(Image.open(f).convert('RGBA')).astype(float);W=b.shape[1]
for x0,x1 in((536,634),(W-634,W-536)): # the corners
    r=b[1060:1134,x0:x1];r[...,3][r[...,:3].max(-1)<22]=0
for x in range(690,W-690): # below the dash everything is solid
    c=b[1000:,x];top=np.argmax(c[:,3]>250);g=c[top:];a=g[:,3:]/255;g[:,:3]=g[:,:3]*a+np.array([3,4,5])*(1-a);g[:,3]=255
Image.fromarray(b.round().astype('uint8')).save(f)
