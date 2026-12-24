# python3 finish.py up.png down.png: fades the shadow out before the picture's edge and saves both for the web
import sys
from PIL import Image, ImageChops
W, H = Image.open(sys.argv[1]).size
def ramp(n, edge):
    return bytes(int(255 * (lambda t: t * t * (3 - 2 * t))(min(1, min(i, n - 1 - i) / edge))) for i in range(n))
edge = W * 37 / 497  # the margin round the case is 40 of 497
fx = Image.frombytes('L', (W, 1), ramp(W, edge)).resize((W, H))
fy = Image.frombytes('L', (1, H), ramp(H, edge)).resize((W, H))
for src, name in zip(sys.argv[1:], ('up', 'down')):
    im = Image.open(src)
    im.putalpha(ImageChops.multiply(im.getchannel('A'), ImageChops.multiply(fx, fy)))
    im.save(f'cg100-new/body-{name}.webp', quality=90, method=6)
