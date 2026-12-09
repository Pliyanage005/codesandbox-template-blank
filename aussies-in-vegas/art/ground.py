# Yellow tiled ground, one per slide (seeded). python art/ground.py N -> art/ground-1..N.png (1080x1440)
import random, math, sys, os
from PIL import Image, ImageDraw
Y = [(255, 226, 0), (254, 206, 0), (250, 187, 5), (250, 169, 0)]
W, H, S = 1080, 1440, 270
def ground(seed):
    r = random.Random(seed)
    im = Image.new('RGB', (W, H), Y[1]); d = ImageDraw.Draw(im)
    for gy in range(0, H + S, S):
        for gx in range(0, W + S, S):
            a, b = r.sample(Y, 2)
            d.rectangle([gx, gy, gx + S, gy + S], fill=a)
            if r.random() < .5: d.polygon([(gx, gy), (gx + S, gy), (gx, gy + S)], fill=b)
            else: d.polygon([(gx + S, gy), (gx + S, gy + S), (gx, gy + S)], fill=b)
    sw = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(sw)
    for _ in range(3):
        cx, cy, R = r.uniform(-300, W + 300), r.uniform(-300, H + 300), r.uniform(600, 1000)
        sd.ellipse([cx - R, cy - R, cx + R, cy + R], outline=255, width=int(r.uniform(140, 220)))
    im = Image.composite(Image.new('RGB', (W, H), (247, 160, 0)), im, sw.point(lambda v: v * 58 // 100))
    dots = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(dots)
    for _ in range(2):
        ang = r.uniform(0, math.pi); ux, uy = math.cos(ang), math.sin(ang)
        cx, cy = r.uniform(0, W), r.uniform(0, H); band = r.uniform(220, 360)
        for y in range(0, H, 15):
            for x in range(0, W, 15):
                t = ((x - cx) * ux + (y - cy) * uy) / band
                if -1 < t < 1:
                    rad = 5.2 * (1 - abs(t)) ** 1.4
                    if rad > 1: dd.ellipse([x - rad, y - rad, x + rad, y + rad], fill=255)
    return Image.composite(Image.new('RGB', (W, H), (255, 236, 90)), im, dots.point(lambda v: v * 70 // 100))
here = os.path.dirname(os.path.abspath(__file__))
for i in range(1, int(sys.argv[1]) + 1): ground(i * 17).save(os.path.join(here, f'ground-{i}.png'))
