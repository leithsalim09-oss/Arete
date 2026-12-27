import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.makedirs(HERE+'/out',exist_ok=True)
import sys,numpy as np
from PIL import Image,ImageFilter
def bloom(p,out,w,amt=.35,lift=0,q=82):
    im=Image.open(p).convert('RGB');W,H=im.size
    a=im.resize((W//4,H//4),Image.BOX);hot=a.point(lambda v:max(0,v-150)*2.4)
    g=np.zeros((H//4,W//4,3),np.float32)
    for r,k in(((2,.5),(8,.6),(28,.9)) if 'red' not in p else ((2,.6),(5,.5))): g+=np.asarray(hot.filter(ImageFilter.GaussianBlur(r)),np.float32)*k
    g=Image.fromarray(np.clip(g*amt,0,255).astype('uint8')).resize((W,H),Image.BICUBIC)
    x=255-(255-np.asarray(im).astype(np.uint16))*(255-np.asarray(g).astype(np.uint16))//255
    im=Image.fromarray(x.astype('uint8'))
    if w!=W: im=im.resize((w,H*w//W),Image.LANCZOS)
    im.save(out,quality=q,method=6);print(out,im.size)
if __name__=='__main__': 
    import os;o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for n,s,a in(('air','air2',.5),('top','top',.35),('grid','grid',.45),('red','red',.7)): bloom(f'{HERE}/out/{s}.png',f'{o}/{n}.webp',Image.open(f'{HERE}/out/{s}.png').size[0],a)
