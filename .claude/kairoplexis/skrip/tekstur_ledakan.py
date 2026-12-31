# python tekstur_ledakan.py  ->  ramp.png, pita.png, dan peta nyalanya, di folder tempat perintah dijalankan
import numpy as np, cv2
def sm(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
x = np.linspace(0, 1, 256); P = [0, .2, .38, .56, .76, 1]; C = np.array([(16, 6, 30), (58, 10, 66), (170, 18, 58), (255, 84, 22), (255, 178, 84), (255, 246, 214)])
g = np.random.default_rng(8)
def nz(b, k): return cv2.resize(g.random((b, k)).astype(np.float32), (1024, 512), interpolation=cv2.INTER_CUBIC) - .5
X = np.linspace(0, 1, 1024)[None].repeat(512, 0); s = nz(40, 7) * .26 + nz(110, 14) * .18 + nz(220, 30) * .08  # serat memanjang searah panas
X = np.clip(X + s * (1 - np.abs(X * 2 - 1) ** 3), 0, 1)
r = np.stack([np.interp(X, P, C[:, i]) for i in range(3)], -1)
cv2.imwrite("ramp.png", r[..., ::-1].astype(np.uint8)); cv2.imwrite("ramp_nyala.png", (sm(.14, .8, X) * 255).astype(np.uint8))
rng = np.random.default_rng(2); H, L = 170, 512; out, ny = [], []
for ujung, inti in (((255, 74, 20), (255, 238, 205)), ((190, 10, 40), (255, 130, 50)), ((78, 26, 235), (214, 176, 255))):
    n = cv2.resize(rng.random((34, 9)).astype(np.float32), (L, H), interpolation=cv2.INTER_CUBIC) * .6 + cv2.resize(rng.random((85, 24)).astype(np.float32), (L, H), interpolation=cv2.INTER_CUBIC) * .4
    v, u = np.mgrid[0:1:H * 1j, 0:1:L * 1j]; e = np.abs(v - .5) * 2
    a = np.clip((sm(.35, .75, n) * .75 + sm(.72, .95, e) * 1.1) * sm(1, .96, e), 0, 1) * sm(0, .12, u) * sm(1, .8, u)
    c = np.array(ujung) + (np.array(inti) - np.array(ujung)) * sm(.45, 1, a)[..., None]
    out.append(np.dstack([c[..., ::-1], a * 255])); ny.append(a * .7 + .3)
out, ny = np.vstack(out[::-1]), np.vstack(ny[::-1])  # v = 0 di bawah gambar
cv2.imwrite("pita.png", cv2.resize(out, (512, 512)).clip(0, 255).astype(np.uint8)); cv2.imwrite("pita_nyala.png", cv2.resize(ny * 255, (512, 512)).clip(0, 255).astype(np.uint8))
