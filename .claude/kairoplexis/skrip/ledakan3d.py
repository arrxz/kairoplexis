# blender -b -P ledakan3d.py -- <folder keluaran>
# Ledakan 3D untuk Roblox: bola api 16 tahap yang pecah, mahkota lidah api, pita pusaran, dan bola kelopak.
# UV: api memakai u = panas (0 gelap, 1 putih) pada ramp.png; pita dan kelopak memakai pita.png (u = panjang, v = lebar, 3 warna bertumpuk).
import bpy, math, json, random
from mathutils import Vector, Matrix, noise
import os, sys
OUT = os.path.join(os.path.abspath(sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "."), "")
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; random.seed(5); info = {}
def tambah(nama, v, f, uv):
    me = bpy.data.meshes.new(nama)
    lo = [min(p[i] for p in v) for i in range(3)]; hi = [max(p[i] for p in v) for i in range(3)]; t = Vector([(a + b) / 2 for a, b in zip(lo, hi)])
    me.from_pydata([tuple(Vector(p) - t) for p in v], [], f); L = me.uv_layers.new()
    for l in me.loops: L.data[l.index].uv = uv[l.vertex_index]
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(nama, me); o.location = t; S.collection.objects.link(o); me.calc_loop_triangles()
    info[nama] = dict(size=[round(hi[0] - lo[0], 4), round(hi[2] - lo[2], 4), round(hi[1] - lo[1], 4)], pos=[round(t.x, 4), round(t.z, 4), round(-t.y, 4)], segitiga=len(me.loop_triangles))
def halus(a, b, x): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
# --- bola api: kubus yang dibulatkan
N = 32; idx, dasar, muka = {}, [], []
def ttk(p):
    k = tuple(round(c * N) for c in p)
    if k not in idx: idx[k] = len(dasar); dasar.append(Vector([math.tan(c * math.pi / 4) for c in p]).normalized())
    return idx[k]
for s in range(3):
    for t in (-1, 1):
        for i in range(N):
            for j in range(N):
                q = []
                for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    p = [0, 0, 0]; p[s] = t; p[(s + 1) % 3] = -1 + 2 * (i + a) / N; p[(s + 2) % 3] = -1 + 2 * (j + b) / N; q.append(ttk(p))
                muka.append(q if t > 0 else q[::-1])
duri = []
for i in range(34):
    z = 1 - 2 * (i + .5) / 34; r = math.sqrt(1 - z * z); w = i * 2.39996 + random.random() * .5; duri.append((Vector((r * math.cos(w), r * math.sin(w), z)), .3 + .7 * random.random()))
T = 16
for n in range(T):
    u = n / (T - 1); g = .62 + .38 * (1 - (1 - u) ** 3); v, uv, ada = [], [], []
    for d in dasar:
        p = d * 2.7 + Vector((0, 0, -u * .8)); b1, b2, b3 = abs(noise.noise(p)), abs(noise.noise(p * 2.1 + Vector((5, 1, 3)))), noise.noise(p * 6)
        gel = b1 * 1.3 + b2 * .6 + b3 * .07
        s = max(max(0, (d.dot(q) - .92) / .08) ** 2 * k for q, k in duri) * max(0, 1 - u * 1.4)
        v.append(d * g * (.74 + gel * .62 + s * .28))
        uv.append((min(.985, max(.015, .95 * (1 - u) ** .8 + .5 * (1 - min(1, gel * 1.6)) - .10 + s * .2)), abs(((math.atan2(d.x, d.y) / math.pi * 2.5 + d.z * 1.3 + b2 * .6) % 2) - 1)))
        ada.append(noise.noise(p * 1.8 + Vector((9, 4, 2))) * .5 + .5 + gel * .25 + b3 * .1)
    m = -.2 + 1.06 * max(0, (u - .3) / .7) ** .9; f = [q for q in muka if sum(ada[i] for i in q) / 4 > m]
    pakai = sorted({i for q in f for i in q}); ke = {a: b for b, a in enumerate(pakai)}
    tambah(f"Api{n}", [v[i] for i in pakai], [[ke[i] for i in q] for q in f], [uv[i] for i in pakai])
# --- mahkota: lidah api melengkung keluar dari tanah, jari-jari 1
def lidah(kum, akar, naik, keluar, tinggi, lebar, lengkung, puntir, nu=16, nk=6):
    v, f, uv = kum; b0 = len(v); sis = naik.cross(keluar).normalized()
    for i in range(nu + 1):
        t = i / nu; a = lengkung * t ** 1.4; c = akar + (naik * math.sin(1.35 - a) + keluar * math.cos(1.35 - a)) * tinggi * t + sis * puntir * t * t
        l = lebar * (1 - t) ** .8 * (.55 + .9 * t * (1 - t) * 2 + .45)
        for k in range(nk):
            w = 2 * math.pi * k / nk; v.append(c + sis * math.cos(w) * l + keluar * math.sin(w) * l * .45); uv.append((max(.02, .96 - .9 * t ** .8 - .08 * math.sin(w)), abs(((b0 * .137 + k / nk * .8) % 2) - 1)))
    for i in range(nu):
        for k in range(nk):
            q = (k + 1) % nk; f.append((b0 + i * nk + k, b0 + i * nk + q, b0 + (i + 1) * nk + q, b0 + (i + 1) * nk + k))
Z = Vector((0, 0, 1))
for nama, jml, rad in (("Mahkota", 46, .55), ("Mahkota2", 32, .34)):
    k = ([], [], [])
    for i in range(jml):
        a = 2 * math.pi * (i + random.random() * .6) / jml; d = Vector((math.cos(a), math.sin(a), 0))
        lidah(k, d * rad * (.85 + .3 * random.random()), Z, d, .35 + .75 * random.random() ** 1.5, .02 + .03 * random.random(), .3 + .65 * random.random(), random.uniform(-.25, .25))
    tambah(nama, *k)
# --- lembar pita: u panjang, v lebar, w warna 0..2
def lembar(kum, titik, w, nu, nv):
    v, f, uv = kum; b0 = len(v)
    for i in range(nu + 1):
        for j in range(nv + 1): v.append(titik(i / nu, j / nv)); uv.append((.01 + .98 * i / nu, (w + .03 + .94 * j / nv) / 3))
    for i in range(nu):
        for j in range(nv): a = b0 + i * (nv + 1) + j; f.append((a, a + nv + 1, a + nv + 2, a + 1))
k = ([], [], [])
for i in range(7):  # pusaran: pita melilit naik, jari-jari 1 dan tinggi 4
    a0, put, r0, z0, tg = i * 2.4, 4.2 + 2 * random.random(), .45 + .5 * random.random(), .3 * random.random(), 2.4 + 1.3 * random.random()
    def t(u, v): a = a0 + u * put; r = r0 * (1.15 - .75 * u) + .05 * v; return Vector((math.cos(a) * r, math.sin(a) * r, z0 + tg * u ** 1.15 + (v - .5) * .5 * math.sin(math.pi * min(1, u + .05)) ** .7))
    lembar(k, t, i % 3, 56, 3)
tambah("Pusar", *k)
k = ([], [], [])
for i in range(40):  # kelopak, jari-jari sekitar 1
    z = 1 - 2 * (i + .5) / 40; q = math.sqrt(1 - z * z); a = i * 2.39996; d = Vector((q * math.cos(a), q * math.sin(a), z))
    s = Matrix.Rotation(random.random() * 6.28, 3, d) @ d.orthogonal().normalized(); m = d.cross(s); L, Wd, lk = .72 + .28 * random.random(), .17 + .09 * random.random(), .8 + .6 * random.random()
    def t(u, v): b = u * lk; w = (v - .5) * 2 * Wd * math.sin(math.pi * min(1, .04 + u ** .8 * .96)); return (d * math.cos(b) + s * math.sin(b)) * (.12 + u * L * .88) + m * w - d * abs(w) * .35
    lembar(k, t, 0 if i % 5 == 0 else i % 3, 18, 4)
tambah("Kelopak", *k)
json.dump(info, open(OUT + "ledakan3d.json", "w"), indent=0); print({a: b["segitiga"] for a, b in info.items()})
bpy.ops.export_scene.gltf(filepath=OUT + "ledakan3d.glb", export_yup=True, export_materials='NONE'); bpy.ops.wm.save_as_mainfile(filepath=OUT + "ledakan3d.blend")
