"""Makes the wood and carpet pictures (own patterns, nothing downloaded)."""
import numpy as np, pathlib
from PIL import Image, ImageFilter
D = pathlib.Path(__file__).resolve().parent / "out/signs"; D.mkdir(parents=True, exist_ok=True); r = np.random.default_rng(3)
def smooth(h, w, sy, sx):
    a = np.asarray(Image.fromarray((r.random((max(2, h//sy), max(2, w//sx)))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC), float)/255
    return a
H, Wd = 512, 1024; img = np.zeros((H, Wd, 3)); n = 5
for k in range(n):                                         # five boards, grain along the length
    a, b = k*H//n, (k+1)*H//n; h = b-a; y = np.arange(h)[:, None]/h
    warp = smooth(h, Wd, 40, 260)*3 + smooth(h, Wd, 20, 120)*.6
    ring = .5+.5*np.sin(2*np.pi*(y*5+warp)); fine = smooth(h, Wd, 2, 90)
    v = (.72+.16*ring+.16*fine)*r.uniform(.88, 1.06); img[a:b] = v[..., None]*np.array([150, 98, 58]); img[a:a+2] *= .45
Image.fromarray(img.clip(0,255).astype(np.uint8)).save(D/"wood.png")
S = 512; y, x = np.mgrid[:S, :S]/S; c = np.zeros((S, S, 3)); c[:] = [92, 38, 44]          # carpet: medallions, border lines, pile noise
u, v = (x*2)%1-.5, (y*2)%1-.5; d = abs(u)+abs(v); rr = np.hypot(u, v)
c[d < .42] = [44, 56, 88]; c[(d < .42)&(d > .37)] = [196, 164, 110]; c[rr < .2] = [150, 62, 50]; c[(rr < .2)&(rr > .165)] = [214, 190, 140]
c[(rr < .13)&(np.cos(8*np.arctan2(v, u)) > 0)] = [214, 190, 140]
c *= (.82+.32*r.random((S, S)))[..., None]; c = np.asarray(Image.fromarray(c.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)))
Image.fromarray(c).save(D/"carpet.png")
N = 1024; g = np.random.default_rng(3); y, x = np.mgrid[:N, :N]                              # a plain blue-grey carpet, for pictures to show people
def soft(b):
    a = np.tile(g.integers(0, 256, (N, N), dtype=np.uint8), (3, 3)); a = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(b)), float)[N:2*N, N:2*N]; return (a - a.mean()) / a.std()
z = 1 + .035*soft(1.2) + .02*soft(14); z *= 1 + .05*np.where(((x//512) + (y//512)) % 2, np.sin(2*np.pi*x/16), np.sin(2*np.pi*y/16))
e = np.minimum(np.minimum(x % 512, 511 - x % 512), np.minimum(y % 512, 511 - y % 512)); z *= np.where(e < 2, .85, 1)
Image.fromarray(np.clip(z[..., None]*np.array([74, 84, 100]), 0, 255).astype(np.uint8)).save(D/"carpet_plain.png")
