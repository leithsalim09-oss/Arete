"""Renders the body and keys of the fx-CG100 in Blender (pip install bpy).

python3 render.py legends/ out.png [up|down] [scale] [samples]
Units: one Blender unit is 10 case pixels. The case is 417 by 888 pixels, the same numbers style.css uses.
legends/ holds faces.png and labels.png, made by legend.js. Key positions come from keys.json, measured from photos of a real one.
"""
import bpy, sys, math, json, os
from mathutils import Vector

legend, out, state = sys.argv[1], sys.argv[2], sys.argv[3]
scale, samples = float(sys.argv[4]), int(sys.argv[5])
W, H, M = 417, 888, 40  # case size and the margin kept for its shadow
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
col = scene.collection


def at(x, y, z=0.0):
    """case pixels (y down) to scene units"""
    return Vector(((x - W / 2) / 10, (H / 2 - y) / 10, z))


# ---------- materials ----------
PRINT = {k: bpy.data.images.load(f'{legend}/{k}.png') for k in ('faces', 'labels')}


def plastic(name, rgb, rough, grain=0.0, grain_size=40, coat=0.0, spec=0.5, print_on='labels', sub=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = 0.08
    b.inputs['Base Color'].default_value = (*rgb, 1)
    if sub:
        b.inputs['Subsurface Weight'].default_value = sub
        b.inputs['Subsurface Radius'].default_value = (0.5, 0.45, 0.4)
        b.inputs['Subsurface Scale'].default_value = 0.4
    geo = n.new('ShaderNodeNewGeometry')
    if print_on:
        # the labels are printed straight down on to whatever is below them
        mp = n.new('ShaderNodeMapping')
        mp.vector_type = 'POINT'
        mp.inputs['Location'].default_value = (0.5, 0.5, 0)
        mp.inputs['Scale'].default_value = (10 / W, 10 / H, 1)
        t = n.new('ShaderNodeTexImage')
        t.image = PRINT[print_on]
        t.extension = 'CLIP'
        t.interpolation = 'Cubic'
        mix = n.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        mix.inputs['A'].default_value = (*rgb, 1)
        l.new(geo.outputs['Position'], mp.inputs['Vector'])
        l.new(mp.outputs['Vector'], t.inputs['Vector'])
        l.new(t.outputs['Color'], mix.inputs['B'])
        l.new(t.outputs['Alpha'], mix.inputs['Factor'])
        l.new(mix.outputs['Result'], b.inputs['Base Color'])
    if grain:
        tex = n.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value = grain_size
        tex.inputs['Detail'].default_value = 3
        bump = n.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = grain
        bump.inputs['Distance'].default_value = 0.02
        l.new(geo.outputs['Position'], tex.inputs['Vector'])
        l.new(tex.outputs['Fac'], bump.inputs['Height'])
        l.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


BODY = plastic('body', (0.016, 0.016, 0.018), 0.44, grain=0.9, grain_size=15)
EDGE = plastic('edge', (0.034, 0.034, 0.038), 0.40, grain=0.5, grain_size=15, print_on=None)
PANEL = plastic('panel', (0.0015, 0.0015, 0.0018), 0.10, coat=0.6)
RING = plastic('ring', (0.055, 0.055, 0.062), 0.26, coat=0.35, print_on=None)
WELL = plastic('well', (0.006, 0.006, 0.007), 0.32, print_on=None)
LIGHT = plastic('light', (0.83, 0.835, 0.845), 0.20, coat=0.55, sub=0.06, print_on='faces')
DARK = plastic('dark', (0.014, 0.014, 0.016), 0.36, grain=0.15, grain_size=30, coat=0.15, print_on='faces')
TEAL = plastic('teal', (0.13, 0.72, 0.60), 0.20, coat=0.55, sub=0.05, print_on='faces')
ORANGE = plastic('orange', (0.92, 0.29, 0.012), 0.20, coat=0.55, sub=0.05, print_on='faces')


# ---------- shapes ----------
def rounded(x, y, w, h, r, steps=14):
    """corner points of a rounded rectangle, anticlockwise in the scene; r may be four radii (tl, tr, br, bl)"""
    rs = r if isinstance(r, (list, tuple)) else [r] * 4
    pts = []
    for (cx, cy, a0), q in zip([(x, y, 90), (x + w, y, 0), (x + w, y + h, 270), (x, y + h, 180)], rs):
        ox = cx + (q if cx == x else -q)
        oy = cy + (q if cy == y else -q)
        arc = [(ox + q * math.cos(math.radians(a0 + 90 - 90 * i / steps)), oy - q * math.sin(math.radians(a0 + 90 - 90 * i / steps))) for i in range(steps + 1)]
        pts += arc
    return pts


def circle(x, y, r, n=72):
    return [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def slab(name, loops, z0, z1, bevel, mat, res=5):
    """a flat plate from z0 to z1 with holes, its edges rounded by bevel"""
    c = bpy.data.curves.new(name, 'CURVE')
    c.dimensions = '2D'
    c.fill_mode = 'BOTH'
    for pts in loops:
        s = c.splines.new('POLY')
        s.points.add(len(pts) - 1)
        for p, (x, y) in zip(s.points, pts):
            p.co = (*at(x, y).xy, 0, 1)
        s.use_cyclic_u = True
    c.extrude = (z1 - z0) / 2 - bevel
    c.bevel_depth = bevel
    c.bevel_resolution = res
    c.offset = -bevel
    o = bpy.data.objects.new(name, c)
    o.location.z = (z0 + z1) / 2
    o.data.materials.append(mat)
    col.objects.link(o)
    return o


def dome(x, y, r, top, mat, dish=0.0, edge=0.42, foot=-0.6):
    """a round key: a straight wall, a soft shoulder and a top that is very slightly dished or crowned"""
    r /= 10
    prof = [(r, foot), (r, top - edge)]
    for i in range(1, 15):
        a = math.pi / 2 * i / 14
        prof.append((r - edge * 1.25 * (1 - math.cos(a)), top - edge + edge * math.sin(a)))
    inner = prof[-1][0]
    for i in range(1, 17):
        q = inner * (1 - i / 16)
        prof.append((q, top - dish * (1 - (q / inner) ** 2)))
    n = 128
    verts, faces = [], []
    c = at(x, y)
    for q, z in prof[:-1]:
        verts += [(c.x + q * math.cos(2 * math.pi * k / n), c.y + q * math.sin(2 * math.pi * k / n), z) for k in range(n)]
    verts.append((c.x, c.y, prof[-1][1]))
    rings = len(prof) - 1
    for j in range(rings - 1):
        for k in range(n):
            faces.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    for k in range(n):
        faces.append(((rings - 1) * n + k, (rings - 1) * n + (k + 1) % n, len(verts) - 1))
    me = bpy.data.meshes.new('key')
    me.from_pydata(verts, [], faces)
    me.polygons.foreach_set('use_smooth', [True] * len(faces))
    o = bpy.data.objects.new('key', me)
    o.data.materials.append(mat)
    col.objects.link(o)
    return o


KEYS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys.json')))
SMALL, LARGE = KEYS['SMALL'], KEYS['BIG']
TOP, BIG = SMALL['x'], LARGE['x']
R1, R2, R3, R4, R5 = SMALL['y']
PADS = [(TOP[3], R1), (TOP[2], R2), (TOP[3], R2), (TOP[4], R2), (TOP[3], SMALL['down'])]
press = -0.5 if state == 'down' else 0.0

holes, keys = [], []
for x in TOP[:5]:
    keys += [((x, y), KEYS['dark'], DARK, 'dk') for y in (R1, R2)]
for x in TOP:
    keys += [((x, R3), SMALL['r'], LIGHT, 'lt')] if x != TOP[3] else []
    keys += [((x, y), SMALL['r'], LIGHT, 'lt') for y in (R4, R5)]
for x in BIG:
    keys += [((x, y), LARGE['r'], LIGHT, 'big') for y in LARGE['y']]
for (x, y), r, mat, kind in keys:
    if (x, y) in PADS:
        continue
    holes.append(circle(x, y, r + 1.1))
    mat = {(TOP[0], R3): TEAL, (TOP[1], R3): ORANGE}.get((x, y), mat)
    if kind == 'dk':
        dome(x, y, r, 0.50 + press * 0.8, mat, dish=-0.20, edge=0.34)
    elif kind == 'lt':
        dome(x, y, r, 0.88 + press, mat, dish=-0.10, edge=0.44)
    else:
        dome(x, y, r, 1.0 + press, mat, dish=-0.14, edge=0.52)
# the cursor pad: four keys in flat sunken rings, joined to OK by arms
cx, cy = PADS[2]


def cross_loop():
    R, a, hub = 26.3, 8, KEYS['ok'] + 1.2
    half, inner = math.asin(a / R), math.asin(a / hub)
    pts = []
    for q, (ex, ey) in enumerate([PADS[3], PADS[4], PADS[1], PADS[0]]):
        th = q * math.pi / 2
        for i in range(61):
            ang = th + math.pi + half + (2 * math.pi - 2 * half) * i / 60
            pts.append((ex + R * math.cos(ang), ey + R * math.sin(ang)))
        for i in range(9):
            ang = th + inner + (math.pi / 2 - 2 * inner) * i / 8
            pts.append((cx + hub * math.cos(ang), cy + hub * math.sin(ang)))
    return pts


holes.append(cross_loop())
moats = [circle(x, y, KEYS['ok'] + 0.6 if (x, y) == (cx, cy) else KEYS['dark'] + 1.5) for x, y in PADS]
slab('ring', [cross_loop()] + moats, -0.5, -0.05, 0.06, RING)
slab('well', [cross_loop()], -0.9, -0.62, 0.05, WELL)
for x, y in PADS:
    ok = (x, y) == (cx, cy)
    dome(x, y, KEYS['ok'] if ok else KEYS['dark'], 0.50 + press * 0.8, DARK, dish=-0.20, edge=0.34)
# page up and down
rx, ry = KEYS['rocker']
holes.append(rounded(rx - 20.9, ry - 45.1, 41.8, 90.2, 20.9, 24))
slab('rocker', [rounded(rx - 19.6, ry - 43.8, 39.2, 87.6, 19.6, 24)], -0.5, 0.42 + press * 0.7, 0.3, DARK, 8)

# the front is a raised plate; the case steps down round it, then flares out to a second edge
STEPS = 24
face = rounded(9, 3.4, W - 18, H - 8, [27, 27, 37, 37], STEPS)
outer = rounded(0, 0, W, H, [35, 35, 44, 44], STEPS)
glass = rounded(11.3, 5.4, W - 22.6, 321.4, [25, 25, 37, 37], STEPS)
gap = rounded(10.8, 4.9, W - 21.6, 322.4, [25.5, 25.5, 37.5, 37.5], STEPS)


def skirt(inner, out, prof, mat):
    """the sides of the case: prof lists (share of the way from the inner outline to the outer one, height)"""
    n, verts, faces = len(inner), [], []
    for t, z in prof:
        verts += [(*at(a + (c - a) * t, b + (d - b) * t).xy, z) for (a, b), (c, d) in zip(inner, out)]
    for j in range(len(prof) - 1):
        faces += [(j * n + k, (j + 1) * n + k, (j + 1) * n + (k + 1) % n, j * n + (k + 1) % n) for k in range(n)]
    me = bpy.data.meshes.new('skirt')
    me.from_pydata(verts, [], faces)
    me.polygons.foreach_set('use_smooth', [True] * len(faces))
    o = bpy.data.objects.new('skirt', me)
    o.data.materials.append(mat)
    col.objects.link(o)


slab('body', [face, gap] + holes, -1.0, 0, 0.16, BODY, 8)
skirt(face, outer, [(0.02, -0.12), (0.05, -0.2), (0.14, -0.55), (0.30, -1.05), (0.46, -1.5), (0.6, -1.7)], BODY)
skirt(face, outer, [(0.54, -1.75), (0.58, -1.55), (0.61, -1.30), (0.65, -1.14), (0.70, -1.08), (0.76, -1.10), (0.86, -1.32), (0.95, -1.8), (0.99, -2.4), (1.0, -3.0), (0.97, -3.6)], EDGE)
slab('back', [rounded(6, 6, W - 12, H - 12, 34, 20)], -3.7, -1.9, 0.1, WELL)
slab('panel', [glass], -1.0, 0.05, 0.05, PANEL, 6)

# ---------- the desk only catches the shadow ----------
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -3.8))
desk = bpy.context.object
desk.is_shadow_catcher = True


# ---------- light: a big window up and to the left, a strip on the right, soft fill ----------
def lamp(loc, size, power, target=(0, 0, 0), size_y=None, colour=(1, 1, 1)):
    d = bpy.data.lights.new('lamp', 'AREA')
    d.shape = 'RECTANGLE'
    d.size, d.size_y = size, size_y or size
    d.energy = power
    d.color = colour
    o = bpy.data.objects.new('lamp', d)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    col.objects.link(o)


lamp((-60, 75, 85), 42, 105000, size_y=26, colour=(1, 0.985, 0.96))
lamp((85, 10, 60), 12, 30000, size_y=70, colour=(0.93, 0.965, 1))
lamp((0, -95, 70), 60, 7000, size_y=20)
lamp((-130, 5, 34), 10, 27000, size_y=110)  # two low strips pick out the edges of the case
lamp((130, 5, 34), 10, 27000, size_y=110)
world = bpy.data.worlds.new('w')
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.75, 0.8, 0.88, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.22

# ---------- camera: far away, so the picture lines up with the clickable areas ----------
cam = bpy.data.cameras.new('cam')
cam.type = 'PERSP'
dist = 190
full = (H + 2 * M) / 10
cam.sensor_fit = 'VERTICAL'
cam.angle = 2 * math.atan(full / 2 / dist)
cam.clip_end = 2000
co = bpy.data.objects.new('cam', cam)
co.location = (0, 0, dist)
col.objects.link(co)
scene.camera = co

r = scene.render
r.engine = 'CYCLES'
r.resolution_x, r.resolution_y = round((W + 2 * M) * scale), round((H + 2 * M) * scale)
r.film_transparent = True
r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGBA'
r.filepath = out
scene.cycles.device = 'CPU'
scene.cycles.samples = samples
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.max_bounces = 6
scene.view_settings.view_transform = 'Standard'
scene.view_settings.exposure = 0.24
scene.view_settings.look = 'Medium High Contrast'
bpy.ops.render.render(write_still=True)
