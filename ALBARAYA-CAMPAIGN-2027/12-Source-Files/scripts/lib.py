"""Albaraya CGI kit: procedural materials, food, box, motorcycle, street. Blender 5.x / Cycles."""
import bpy, math, random, numpy as np, os
from mathutils import Vector, Matrix, Euler, noise
P = os.path.dirname(os.path.abspath(__file__)) + '/'
pi = math.pi
ORANGE = (.88, .127, .0095)       # linear of #F26419
CHAR = (.028, .028, .025)


def reset(w=720, h=1280, samples=24, blur=True, exposure=0.0, look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    c = s.cycles
    c.samples = samples; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'FAST'
    c.max_bounces = 6; c.diffuse_bounces = 1; c.glossy_bounces = 3; c.transmission_bounces = 6
    c.transparent_max_bounces = 12; c.volume_bounces = 0
    c.caustics_reflective = False; c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    r = s.render
    r.resolution_x = w; r.resolution_y = h; r.fps = 24; r.use_persistent_data = True
    r.use_motion_blur = blur; r.motion_blur_shutter = .5
    r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = look
    except Exception: pass
    s.view_settings.exposure = exposure
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True
    set_world((0, 0, 0), 0)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    return s


def set_world(col, st):
    b = bpy.context.scene.world.node_tree.nodes.get('Background')
    b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = st


def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o


def empty(name='e', loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc
    return link(o, parent)


# ---------- materials ----------
def mat(name, col=(.8, .8, .8), rough=.5, metal=0, coat=0, trans=0, ior=1.5, emit=None, es=0, sss=0, ssr=(1, .3, .1), sscale=.02,
        bump=None, noisecol=None, sheen=0, coat_rough=.04, rough_noise=None, coord='Object'):
    m = bpy.data.materials.new(name); m.use_nodes = True
    t = m.node_tree; b = t.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*col, 1); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = coat_rough
    I['Transmission Weight'].default_value = trans; I['IOR'].default_value = ior
    I['Sheen Weight'].default_value = sheen
    if emit: I['Emission Color'].default_value = (*emit, 1); I['Emission Strength'].default_value = es
    if sss:
        I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = ssr; I['Subsurface Scale'].default_value = sscale
    tc = None
    def nz(scale, detail=6, r=.6):
        nonlocal tc
        if tc is None: tc = t.nodes.new('ShaderNodeTexCoord')
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale
        n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = r
        t.links.new(tc.outputs[coord], n.inputs['Vector']); return n
    if noisecol:   # (scale, [(pos,col)...])
        n = nz(noisecol[0]); r = t.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        st = noisecol[1]
        while len(e) < len(st): e.new(.5)
        for el, (p, c) in zip(e, st): el.position = p; el.color = (*c, 1)
        t.links.new(n.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], I['Base Color'])
    if rough_noise:  # (scale, lo, hi, p0, p1)
        n = nz(rough_noise[0]); r = t.nodes.new('ShaderNodeMapRange')
        r.inputs['To Min'].default_value = rough_noise[1]; r.inputs['To Max'].default_value = rough_noise[2]
        r.inputs['From Min'].default_value = rough_noise[3]; r.inputs['From Max'].default_value = rough_noise[4]
        t.links.new(n.outputs[0], r.inputs['Value']); t.links.new(r.outputs[0], I['Roughness'])
    if bump:       # (scale, strength, distance)
        n = nz(bump[0], 8); bn = t.nodes.new('ShaderNodeBump'); bn.inputs['Strength'].default_value = bump[1]; bn.inputs['Distance'].default_value = bump[2]
        t.links.new(n.outputs[0], bn.inputs['Height']); t.links.new(bn.outputs[0], I['Normal'])
    return m


def emis(name, col, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s; t.links.new(e.outputs[0], o.inputs[0]); return m


def decal_mat(img, col=ORANGE, emit=0, rough=.35):
    m = mat('decal', col, rough, coat=.4, emit=col, es=emit); t = m.node_tree
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(P + 'assets/' + img, check_existing=True); i.extension = 'CLIP'
    t.links.new(i.outputs['Alpha'], t.nodes['Principled BSDF'].inputs['Alpha']); return m


# ---------- geometry ----------
def mesh(name, v, f, m=None, smooth=True, parent=None, sub=0, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, x)) for x in v], [], [tuple(int(i) for i in q) for q in f]); me.update()
    if uv is not None:
        l = me.uv_layers.new()
        for p in me.polygons:
            for li, vi in zip(p.loop_indices, p.vertices): l.data[li].uv = uv[vi]
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me)
    if m: me.materials.append(m)
    link(o, parent)
    if sub: x = o.modifiers.new('s', 'SUBSURF'); x.levels = x.render_levels = sub
    return o


def inst(o, loc=(0, 0, 0), rot=(0, 0, 0), scale=1, parent=None):
    n = o.copy(); n.location = loc; n.rotation_euler = rot; n.scale = (scale,) * 3 if np.isscalar(scale) else scale
    n.parent = parent; bpy.context.scene.collection.objects.link(n); return n


def grid_faces(n, k, wrap_n=False, wrap_k=True):
    f = []
    for i in range(n if wrap_n else n - 1):
        for j in range(k if wrap_k else k - 1):
            a = i * k + j; b = i * k + (j + 1) % k; c = ((i + 1) % n) * k + (j + 1) % k; d = ((i + 1) % n) * k + j
            f.append((a, b, c, d))
    return f


def lathe(name, prof, m=None, seg=64, parent=None, closed=False, disp=None, axis='z', smooth=True, sharp=35):
    """prof: list of (r,z)."""
    v = []
    for r, z in prof:
        for j in range(seg):
            a = 2 * pi * j / seg; p = Vector((r * math.cos(a), r * math.sin(a), z))
            if disp: p = disp(p, a)
            v.append(p)
    if axis == 'y': v = [(p[0], p[2], p[1]) for p in v]
    if axis == 'x': v = [(p[2], p[0], p[1]) for p in v]
    o = mesh(name, v, grid_faces(len(prof), seg, wrap_n=closed), m, smooth, parent)
    if smooth and sharp: auto_smooth(o, sharp)
    return o


def auto_smooth(o, deg=35):
    try: o.data.set_sharp_from_angle(angle=math.radians(deg))
    except Exception: pass


def box(name, size, m=None, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.01, seg=3, parent=None):
    x, y, z = [s / 2 for s in size]
    v = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(name, v, f, m, True, parent); o.location = loc; o.rotation_euler = rot
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = min(bevel, min(size) * .49); b.segments = seg; b.limit_method = 'NONE'; b.harden_normals = True
    return o


def tube(name, pts, r, m=None, parent=None, cyclic=False, res=6, smooth=True, radii=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; c.resolution_u = 10
    if smooth and len(pts) > 2:
        s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
        for i, (b, p) in enumerate(zip(s.bezier_points, pts)):
            b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'; b.radius = radii[i] if radii else 1
    else:
        s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
        for b, p in zip(s.points, pts): b.co = (*p, 1)
    s.use_cyclic_u = cyclic
    o = bpy.data.objects.new(name, c)
    if m: c.materials.append(m)
    return link(o, parent)


def holed_disc(name, R, r, holes, th, m, parent=None, bevel=.0006):
    """2D filled curve with holes [(x,y,rad)]; lies in XY, extruded z."""
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = th / 2; c.bevel_depth = bevel; c.resolution_u = 16
    for x, y, q in [(0, 0, R), (0, 0, r)] + holes:
        s = c.splines.new('BEZIER'); s.bezier_points.add(3)
        for i, b in enumerate(s.bezier_points):
            a = i * pi / 2; b.co = (x + q * math.cos(a), y + q * math.sin(a), 0)
            t = Vector((-math.sin(a), math.cos(a), 0)) * q * .5523; b.handle_left = b.co - t; b.handle_right = b.co + t
        s.use_cyclic_u = True
    c.materials.append(m); return link(bpy.data.objects.new(name, c), parent)


def loft(name, st, m, parent=None, k=32, sub=1):
    """stations (x, zc, halfw, halfh, exponent) along x -> superellipse skin."""
    v = []
    for x, zc, hw, hh, e in st:
        for j in range(k):
            a = 2 * pi * j / k; c, s = math.cos(a), math.sin(a)
            v.append((x, hw * math.copysign(abs(c) ** (2 / e), c), zc + hh * math.copysign(abs(s) ** (2 / e), s)))
    f = grid_faces(len(st), k); f.append(tuple(range(k))[::-1]); f.append(tuple(range((len(st) - 1) * k, len(st) * k)))
    return mesh(name, v, f, m, True, parent, sub)


def decal(img, w, m, loc, rot, parent=None):
    i = bpy.data.images.load(P + 'assets/' + img, check_existing=True); h = w * i.size[1] / i.size[0]
    o = mesh('decal', [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)], m, False, parent, 0,
             [(0, 0), (1, 0), (1, 1), (0, 1)])
    o.location = loc; o.rotation_euler = rot; return o


# ---------- light / camera / animation ----------
def area(loc, target, size, power, col=(1, 1, 1), sy=None, cam=False):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('a', l); o.location = loc; o.visible_camera = cam; aim(o, target); return link(o)


def point(loc, power, col=(1, 1, 1), r=.05, parent=None):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = power; l.color = col; l.shadow_soft_size = r
    o = bpy.data.objects.new('p', l); o.location = loc; o.visible_camera = False; return link(o, parent)


def spot(loc, target, power, col=(1, 1, 1), ang=50, blend=.5, r=.05):
    l = bpy.data.lights.new('s', 'SPOT'); l.energy = power; l.color = col; l.spot_size = math.radians(ang); l.spot_blend = blend; l.shadow_soft_size = r
    o = bpy.data.objects.new('s', l); o.location = loc; aim(o, target); return link(o)


def aim(o, t):
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(t) - Vector(o.location)).to_track_quat('-Z', 'Y')


def camera(loc, target, lens=50, fstop=None, focus=None):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .005; c.clip_end = 500
    o = link(bpy.data.objects.new('c', c)); o.location = loc; aim(o, target); bpy.context.scene.camera = o
    if fstop:
        c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
    return o


def bake(fn, f0, f1, objs, data=()):
    """fn(f) mutates state each frame; key transforms on objs and (id, path) data."""
    for f in range(f0, f1 + 1):
        fn(f)
        for o in objs:
            o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
            o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
        for d, p in data: d.keyframe_insert(p, frame=f)


def cam_set(c, loc, tgt, roll=0, focus=None, shake=0, f=0):
    if shake: loc = Vector(loc) + shake * Vector((noise.noise((f * .07, 0, 0)), noise.noise((0, f * .07, 3)), noise.noise((7, 0, f * .07))))
    prev = c.rotation_quaternion.copy(); c.location = loc; aim(c, tgt)
    if roll: c.rotation_quaternion = c.rotation_quaternion @ Euler((0, 0, roll)).to_quaternion()
    if prev.dot(c.rotation_quaternion) < 0: c.rotation_quaternion.negate()
    if c.data.dof.use_dof: c.data.dof.focus_distance = (Vector(focus or tgt) - Vector(loc)).length


def ss(a, b, x):
    x = min(max((x - a) / (b - a), 0), 1); return x * x * (3 - 2 * x)


def ease_out(a, b, x, p=3):
    x = min(max((x - a) / (b - a), 0), 1); return 1 - (1 - x) ** p


def lerp(a, b, t): return Vector(a).lerp(Vector(b), t) if hasattr(a, '__len__') else a + (b - a) * t


def render(path, frames=None):
    s = bpy.context.scene
    if frames is None:
        s.render.filepath = path; bpy.ops.render.render(write_still=True); return
    os.makedirs(path, exist_ok=True)
    for f in frames:
        p = f'{path}/{f:04d}.png'
        if os.path.exists(p): continue
        s.frame_set(f); s.render.filepath = p; bpy.ops.render.render(write_still=True)


def nz(p, s, seed=0): return noise.noise(Vector(p) * s + Vector((seed * 7.3, seed * 3.1, seed)))


# ---------- brand box ----------
def brand_box_dark(s=.42, parent=None, lid_open=0, interior_emit=0):
    root = empty('box', parent=parent)
    body = mat('boxbody', CHAR, .42, coat=.25, coat_rough=.3, bump=(900, .12, .0004))
    trim = mat('boxtrim', ORANGE, .3, coat=.6); ins = mat('boxin', (.75, .73, .7), .35, metal=.6, bump=(60, .3, .002))
    h = s * .95; t = .018 * s / .42
    for sx, sy, lx, ly in ((s, t, 0, s / 2 - t / 2), (s, t, 0, -s / 2 + t / 2), (t, s - 2 * t, s / 2 - t / 2, 0), (t, s - 2 * t, -s / 2 + t / 2, 0)):
        box('w', (sx, sy, h), body, (lx, ly, h / 2), bevel=.006, parent=root)
        q = 1e-3
        box('wi', (sx - 2.2 * t if sx > t else t * .2, sy - 2 * t if sy > t else t * .2, h * .96), ins,
            (lx - math.copysign(t * .6, lx) if lx else 0, ly - math.copysign(t * .6, ly) if ly else 0, h / 2), bevel=0, parent=root)
    box('fl', (s * .99, s * .99, t), ins, (0, 0, t), parent=root)
    # corner posts + base trim
    for a in (-1, 1):
        for b in (-1, 1): box('post', (t * 1.9, t * 1.9, h * 1.005), body, (a * (s / 2 - t * .7), b * (s / 2 - t * .7), h / 2), bevel=.009, seg=4, parent=root)
    for zz in (h * .045,):
        for r in (0, pi / 2, pi, -pi / 2):
            box('trim', (s * .9, t * .25, h * .018), trim, (math.sin(r) * (s / 2 + t * .02), -math.cos(r) * (s / 2 + t * .02), zz), (0, 0, r), .001, parent=root)
    lid = empty('lid', (0, s / 2, h), root)
    box('lidt', (s * 1.03, s * 1.03, h * .1), body, (0, -s / 2, h * .055), bevel=.014, seg=5, parent=lid)
    box('lidtrim', (s * 1.034, s * 1.034, h * .012), trim, (0, -s / 2, h * .022), bevel=.001, parent=lid)
    box('lidin', (s * .9, s * .9, h * .02), ins, (0, -s / 2, -h * .004), bevel=.004, parent=lid)
    box('latch', (s * .13, t * .7, h * .13), mat('latch', (.02, .02, .02), .3, metal=.8), (0, -s - t * .6, h * .02), bevel=.004, parent=lid)
    dm = decal_mat('logo_orange.png', emit=.25)
    for r in (0, pi / 2, -pi / 2):
        decal('logo_orange.png', s * .52, dm, (math.sin(r) * (s / 2 + .0015), -math.cos(r) * (s / 2 + .0015), h * .47), (pi / 2, 0, r), root)
    lid.rotation_euler.x = -lid_open
    return root, lid, h


# ---------- food ----------
def brand_box(s=.42, parent=None, lid_open=0, interior_emit=0):
    """campaign hero prop: orange nylon thermal bag. same API as before: root, lid pivot, height"""
    root = empty('box', parent=parent)
    M = bpy.data.materials
    fab = M.get('nyl') or mat('nyl', rough=.5, sheen=.25, noisecol=(3.2 / s, [(.3, (.80, .105, .007)), (.7, (.95, .155, .012))]), bump=(5.5 / s, .42, .012 * s))
    if not M['nyl'].node_tree.nodes.get('wv'):
        t = fab.node_tree; N = t.nodes; w = N.new('ShaderNodeTexNoise'); w.name = 'wv'; w.inputs['Scale'].default_value = 700; tc = [n for n in N if n.type == 'TEX_COORD'][0]; t.links.new(tc.outputs['Object'], w.inputs['Vector'])
        b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .16; b2.inputs['Distance'].default_value = .0008; b1 = [n for n in N if n.type == 'BUMP' and n != b2][0]; t.links.new(w.outputs[0], b2.inputs['Height']); t.links.new(b1.outputs[0], b2.inputs['Normal']); t.links.new(b2.outputs[0], N['Principled BSDF'].inputs['Normal'])
    blk = M.get('web') or mat('web', (.012, .012, .013), .6, bump=(260, .5, .001)); ins = M.get('foil') or mat('foil', (.72, .70, .67), .28, metal=.85, bump=(26 / s * .4, .55, .006)); ref = M.get('refl') or mat('refl', (.62, .62, .60), .32, metal=.5, coat=.3)
    h = s * .95; t = .020 * s / .42
    for sx, sy, lx, ly in ((s, t, 0, s / 2 - t / 2), (s, t, 0, -s / 2 + t / 2), (t, s - 2 * t, s / 2 - t / 2, 0), (t, s - 2 * t, -s / 2 + t / 2, 0)):
        box('w', (sx, sy, h), fab, (lx, ly, h / 2), bevel=.009, seg=4, parent=root)
        box('wi', (sx - 2.2 * t if sx > t else t * .2, sy - 2 * t if sy > t else t * .2, h * .96), ins, (lx - math.copysign(t * .6, lx) if lx else 0, ly - math.copysign(t * .6, ly) if ly else 0, h / 2), bevel=0, parent=root)
    box('fl', (s * .99, s * .99, t), ins, (0, 0, t), parent=root)
    e = s / 2 - .003 * s
    for a in (-1, 1):
        for b in (-1, 1): tube('pip', [(a * e, b * e, .004), (a * e, b * e, h - .004)], .0095 * s, blk, root, smooth=False)
    for z in (.012 * s, h - .010 * s): tube('pip', [(-e, -e, z), (e, -e, z), (e, e, z), (-e, e, z)], .0085 * s, blk, root, cyclic=True, smooth=False)
    for r in (0, pi / 2, pi, -pi / 2): box('rf', (s * .955, .0016, s * .036), ref, (math.sin(r) * (s / 2 + .001), -math.cos(r) * (s / 2 + .001), h * .115), (0, 0, r), .0005, parent=root)
    lid = empty('lid', (0, s / 2, h), root)
    box('lidt', (s * 1.025, s * 1.025, h * .075), fab, (0, -s / 2, h * .042), bevel=.017 * s / .42, seg=6, parent=lid)
    c = s * 1.025 / 2; tube('pip', [(-c, -c - s / 2, h * .012), (c, -c - s / 2, h * .012), (c, c - s / 2, h * .012), (-c, c - s / 2, h * .012)], .0085 * s, blk, lid, cyclic=True, smooth=False)
    box('lidin', (s * .9, s * .9, h * .02), ins, (0, -s / 2, -h * .004), bevel=.004, parent=lid)
    box('latch', (s * .10, t * .35, h * .17), blk, (0, -s - t * .75, -h * .02), bevel=.003, parent=lid); box('bkl', (s * .125, t * .55, h * .055), M.get('latch') or mat('latch', (.02, .02, .02), .3, metal=.8), (0, -s - t * 1.0, -h * .055), bevel=.004, parent=lid)
    tube('hdl', [(-s * .17, -s / 2, h * .078), (-s * .15, -s / 2, h * .125), (0, -s / 2, h * .155), (s * .15, -s / 2, h * .125), (s * .17, -s / 2, h * .078)], .013 * s, blk, lid)
    dm = M.get('dec_w') or decal_mat('logo_white.png', (.93, .92, .90), emit=.10, rough=.45); dm.name = 'dec_w'
    for r in (0, pi / 2, -pi / 2, pi):
        decal('logo_white.png', s * .50, dm, (math.sin(r) * (s / 2 + .0022), -math.cos(r) * (s / 2 + .0022), h * .53), (pi / 2, 0, r), root)
    lid.rotation_euler.x = -lid_open
    return root, lid, h


def bun_mats():
    return (mat('bun', rough=.32, coat=.35, coat_rough=.25, sss=.25, ssr=(1, .5, .25), sscale=.012, noisecol=(14, [(.3, (.34, .115, .022)), (.5, (.5, .2, .045)), (.72, (.62, .3, .09))]), bump=(55, .16, .004)),
            mat('crumb', (.83, .62, .34), .8, sss=.4, ssr=(1, .7, .4), sscale=.01, bump=(120, .7, .004)),
            mat('seed', (.86, .69, .42), .4, sss=.3, sscale=.004))


def burger(parent=None, R=.1, parts=False, seed=3):
    """returns root and dict of layer empties (z stacked)."""
    rnd = random.Random(seed); root = empty('burger', parent=parent); L = {}
    skin, crumb, seedm = bun_mats()
    def layer(n, z): e = empty(n, (0, 0, z), root); L[n] = e; return e
    dis = lambda k, a, sd: (lambda p, _a: p * (1 + a * nz(p, k, sd)))
    e = layer('bot', 0)
    lathe('b', [(.001, 0), (R * .8, 0), (R * .96, .006), (R * 1.01, .015), (R * .99, .024)], skin, 96, e, disp=dis(12, .03, 1), sharp=0)
    lathe('bc', [(R * .99, .024), (R * .95, .027), (.001, .027)], crumb, 96, e, disp=dis(12, .03, 1), sharp=0)
    def leaf(e, z, sd, r0):
        m = mat('lett', rough=.38, coat=.3, sss=.3, ssr=(.3, 1, .15), sscale=.01, noisecol=(18, [(.3, (.07, .23, .012)), (.55, (.18, .42, .03)), (.75, (.45, .62, .13))]), bump=(60, .5, .003))
        v = []; K = 240; N = 14
        for i in range(N):
            t = i / (N - 1); r = r0 * (.04 + 1.09 * t)
            for j in range(K):
                a = 2 * pi * j / K; w = t ** 3
                zz = z + w * (.011 * math.sin(a * 13 + sd) + .007 * math.sin(a * 29 + 2 * sd) + .012 * nz((math.cos(a), math.sin(a), sd), 4)) - w * .008
                rr = r * (1 + w * .07 * math.sin(a * 21 + sd * 3) + .05 * w * nz((math.cos(a), math.sin(a), 0), 3, sd))
                v.append((rr * math.cos(a), rr * math.sin(a), zz))
        mesh('leaf', v, grid_faces(N, K), m, True, e)
    e = layer('let', .032); leaf(e, 0, 1.0, R); leaf(e, .004, 4.2, R * .97)
    e = layer('tom', .038)
    tm = mat('tom', rough=.12, coat=.6, sss=.35, ssr=(1, .15, .05), sscale=.01, noisecol=(25, [(.35, (.42, .012, .006)), (.7, (.68, .07, .02))]))
    for i in range(3):
        a = i * 2.1 + .4; o = lathe('t', [(.001, 0), (R * .53, 0), (R * .56, .003), (R * .55, .007), (.001, .008)], tm, 48, e, sharp=0)
        o.location = (R * .42 * math.cos(a), R * .42 * math.sin(a), i * .0012); o.rotation_euler = (rnd.uniform(-.06, .06), rnd.uniform(-.06, .06), 0)
    pm = mat('patty', rough=.35, coat=.5, coat_rough=.2, noisecol=(45, [(.3, (.028, .008, .003)), (.55, (.1, .032, .012)), (.75, (.2, .075, .03))]), bump=(170, 1, .009))
    cm = mat('cheese', (.93, .4, .025), .22, coat=.3, sss=.4, ssr=(1, .5, .1), sscale=.012)
    def patty(e):
        lathe('p', [(.001, 0), (R * .6, -.003), (R * .96, -.002), (R * 1.05, .004), (R * 1.08, .012), (R * 1.03, .02), (R * .9, .024), (R * .5, .024), (.001, .024)], pm, 260, e,
              disp=lambda p, a: p * (1 + .05 * nz(p, 75, 2) + .06 * nz(p, 30, 8) + .05 * nz(p, 14, 5)), sharp=0)
    def cheese(e, rot):
        n = 41; S = R * .9; v = []
        for i in range(n):
            for j in range(n):
                x = (i / (n - 1) * 2 - 1) * S; y = (j / (n - 1) * 2 - 1) * S; r = math.hypot(x, y); q = max(0, r - R * .97)
                z = -1.15 * q ** 1.05 - .004 * math.sin(6 * math.atan2(y, x)) * min(1, q / .01); k = 1 - .62 * q / max(r, 1e-6)
                v.append((x * k, y * k, z + .0012 * nz((x, y, 0), 30)))
        o = mesh('ch', v, grid_faces(n, n, wrap_k=False), cm, True, e); o.location.z = .0245; o.rotation_euler.z = rot
        s = o.modifiers.new('so', 'SOLIDIFY'); s.thickness = .0034; s.offset = 1; b = o.modifiers.new('su', 'SUBSURF'); b.levels = b.render_levels = 1
    e = layer('pat', .047); patty(e); cheese(e, .5)
    e = layer('pat2', .075); patty(e); cheese(e, 1.2)
    e = layer('oni', .104)
    om = mat('oni', (.72, .5, .62), .15, coat=.4, sss=.5, ssr=(1, .7, .9), sscale=.01)
    for i in range(5):
        r = R * rnd.uniform(.3, .5); o = lathe('o', [(r + .0025 * math.cos(q), .003 * math.sin(q)) for q in np.linspace(0, 2 * pi, 9)[:-1]], om, 48, e, closed=True, sharp=0)
        a = i * 1.3; o.location = (R * .45 * math.cos(a), R * .45 * math.sin(a), i * .0008)
    e = layer('top', .107)
    prof = [(.001, 0), (R * .95, 0), (R * 1.0, .004)]
    lathe('tc', prof, crumb, 96, e, disp=dis(10, .03, 7), sharp=0)
    H = .058; dome = [(R * 1.0, .004), (R * 1.045, .012)] + [(R * 1.05 * math.cos(q) ** .8, .014 + H * math.sin(q)) for q in np.linspace(.08, pi / 2 - .01, 16)]
    lathe('t', dome, skin, 96, e, disp=dis(10, .03, 7), sharp=0)
    sd = mesh('sd', *uvs(10, 8), seedm, True, e); sd.scale = (0, 0, 0)
    for i in range(130):
        q = math.asin(rnd.uniform(.42, .995)); a = i * 2.39996; r = R * 1.05 * math.cos(q) ** .8; p = Vector((r * math.cos(a), r * math.sin(a), .014 + H * math.sin(q))) * 1.0
        p = p * (1 + .03 * nz(p, 10, 7)); n = Vector((p.x * H / R, p.y * H / R, (p.z - .014) * R / H)).normalized()
        o = inst(sd, p + n * .0004, scale=(.0024, .0037, .0015), parent=e); o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = n.to_track_quat('Z', 'Y') @ Euler((0, 0, rnd.uniform(0, 6))).to_quaternion()
    return root, L


def uvs(n, k):
    v = []
    for i in range(n):
        t = pi * i / (n - 1)
        for j in range(k): a = 2 * pi * j / k; v.append((max(math.sin(t), .001) * math.cos(a), max(math.sin(t), .001) * math.sin(a), -math.cos(t)))
    return v, grid_faces(n, k)


def sphere(name, r, m, parent=None, n=32, k=48):
    v, f = uvs(n, k); return mesh(name, [(a * r, b * r, c * r) for a, b, c in v], f, m, True, parent)


def pizza_mat():
    m = mat('pz', rough=.25, coat=.5, coat_rough=.15, sss=.15, sscale=.01, ssr=(1, .5, .2),
            noisecol=(16, [(.36, (.36, .022, .005)), (.45, (.58, .11, .015)), (.52, (.9, .55, .17)), (.68, (.95, .72, .36)), (.8, (.55, .24, .05))]), bump=(38, .7, .008))
    return m


def leafmesh(m, parent, s=1):
    v = []; n = 13; k = 7
    for i in range(n):
        t = i / (n - 1); w = .42 * math.sin(pi * t ** .8) ** .8
        for j in range(k):
            y = (j / (k - 1) * 2 - 1); v.append((t - .5, y * w, .12 * abs(y) + .1 * math.sin(t * 5) + .03 * math.sin(t * 25) * abs(y)))
    o = mesh('leaf', v, grid_faces(n, k, wrap_k=False), m, True, parent, 1); o.scale = (s,) * 3; return o


def pizza(parent=None, R=.16, seed=1, cut=True):
    rnd = random.Random(seed); root = empty('pizza', parent=parent)
    cr = mat('crust', rough=.6, sss=.2, sscale=.01, noisecol=(22, [(.28, (.09, .025, .006)), (.42, (.4, .16, .035)), (.6, (.68, .38, .13)), (.8, (.8, .55, .26))]), bump=(70, .5, .004))
    pr = [(.001, -.002), (R * .9, -.002), (R * .99, .002), (R * 1.03, .013), (R * 1.0, .023), (R * .95, .025), (R * .9, .018), (R * .87, .010)]
    dk = lambda p, a: Vector((p.x, p.y, p.z)) * (1 + .03 * nz(p, 18, seed)) + Vector((0, 0, (.005 * nz(p, 30, 3)) if p.xy.length > R * .8 else 0))
    lathe('cr', pr, cr, 160, root, disp=dk, sharp=0)
    rs = np.linspace(.001, R * .91, 34)
    lathe('top', [(r, .0125) for r in rs], pizza_mat(), 160, root, disp=lambda p, a: p + Vector((0, 0, .006 * nz(p, 35, 4) + .003 * nz(p, 80, 2))), sharp=0)
    pp = mat('pep', rough=.22, coat=.6, sss=.1, noisecol=(70, [(.35, (.2, .012, .006)), (.6, (.42, .03, .012)), (.8, (.6, .16, .08))]), bump=(100, .3, .002))
    P0 = [(0.02, .01)] + [(.52 * math.cos(a), .52 * math.sin(a)) for a in np.arange(5) * 1.2566 + .3] + [(.78 * math.cos(a), .78 * math.sin(a)) for a in np.arange(9) * .698]
    for x, y in P0:
        r = R * .115 * rnd.uniform(.9, 1.1)
        o = lathe('pe', [(.001, .0015), (r * .7, .0018), (r * .93, .004), (r, .0058), (r * 1.02, .004), (r * .9, 0)], pp, 40, root, disp=lambda p, a: p * (1 + .05 * nz(p, 40, x * 9)), sharp=0)
        o.location = (x * R + rnd.uniform(-.004, .004), y * R + rnd.uniform(-.004, .004), .0135); o.rotation_euler = (rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), 0)
    ol = mat('olive', (.012, .01, .012), .12, coat=.6)
    for i in range(12):
        a = rnd.uniform(0, 6.28); q = R * math.sqrt(rnd.uniform(.03, .62)); r = .006
        o = lathe('ol', [(r + .0024 * math.cos(z), .0024 * math.sin(z)) for z in np.linspace(0, 2 * pi, 9)[:-1]], ol, 24, root, closed=True, sharp=0)
        o.location = (q * math.cos(a), q * math.sin(a), .0175); o.rotation_euler = (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 0)
    bm = mat('basil', rough=.35, coat=.3, sss=.25, ssr=(.3, 1, .1), sscale=.01, noisecol=(5, [(.3, (.025, .12, .012)), (.7, (.09, .27, .03))]), bump=(9, .3, .02))
    for i in range(7):
        a = i * .95 + .5; q = R * rnd.uniform(.2, .72); o = leafmesh(bm, root, .034); o.location = (q * math.cos(a), q * math.sin(a), .019); o.rotation_euler = (rnd.uniform(-.25, .25), rnd.uniform(-.3, .1), rnd.uniform(0, 6))
    return root


def donut(parent=None, glaze=(.055, .014, .005), R=.052, seed=1):
    rnd = random.Random(seed); root = empty('donut', parent=parent); r = .027
    dm = mat('dough', rough=.55, sss=.3, sscale=.01, noisecol=(20, [(.35, (.5, .22, .05)), (.65, (.78, .46, .16))]), bump=(90, .3, .003))
    gm = mat('glaze', glaze, .1, coat=.8, sss=.15, sscale=.008)
    lathe('d', [(R + r * math.cos(q), r * .82 * math.sin(q)) for q in np.linspace(0, 2 * pi, 29)[:-1]], dm, 96, root, closed=True, disp=lambda p, a: p * (1 + .03 * nz(p, 14, seed)), sharp=0)
    N = 22; K = 144; v = []
    for i in range(N):
        for j in range(K):
            a = 2 * pi * j / K; d = .3 * nz((math.cos(a), math.sin(a), 0), 2.2, seed) + .2 * math.sin(a * 9 + seed)
            q = lerp(-.12 + d * .8, pi + .12 - d * .7, i / (N - 1)); e = r + .0032 * math.sin(pi * i / (N - 1)) ** .3
            p = Vector(((R + e * math.cos(q)) * math.cos(a), (R + e * math.cos(q)) * math.sin(a), e * .84 * math.sin(q))); v.append(p * (1 + .03 * nz(p, 14, seed)))
    mesh('g', v, grid_faces(N, K), gm, True, root)
    cols = [mat('s%d' % i, c, .3, coat=.4) for i, c in enumerate([ORANGE, (.9, .87, .8), (.95, .45, .05), (.9, .2, .1)])]
    bs = [tube('sp', [(-.0035, 0, 0), (.0035, 0, 0)], .001, c, root, smooth=False, res=3) for c in cols]
    for b in bs: b.scale = (0, 0, 0)
    for i in range(70):
        a = rnd.uniform(0, 6.28); q = rnd.gauss(pi / 2, .5); e = r + .0036
        p = Vector(((R + e * math.cos(q)) * math.cos(a), (R + e * math.cos(q)) * math.sin(a), e * .84 * math.sin(q))); n = Vector((math.cos(q) * math.cos(a), math.cos(q) * math.sin(a), math.sin(q)))
        o = inst(rnd.choice(bs), p * (1 + .03 * nz(p, 14, seed)), parent=root); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = n.to_track_quat('Z', 'Y') @ Euler((0, 0, rnd.uniform(0, 6))).to_quaternion()
    return root


def cup(parent=None, h=.13):
    root = empty('cup', parent=parent)
    pm = mat('cupm', CHAR, .45, bump=(300, .1, .0005)); lm = mat('lidm', (.012, .012, .012), .25, coat=.3); sl = mat('slv', ORANGE, .5, bump=(250, .2, .001))
    r0, r1 = h * .23, h * .33; rr = lambda z: r0 + (r1 - r0) * z / h
    lathe('c', [(.001, .003), (r0, .003), (r0, 0), (r0 + .001, 0), (rr(h), h)], pm, 96, root)
    lathe('l', [(rr(h) + .0025, h - .003), (rr(h) + .0035, h), (rr(h) + .0025, h + .005), (rr(h) - .003, h + .006), (rr(h) - .005, h + .014), (rr(h) - .008, h + .016), (rr(h) - .011, h + .012), (.001, h + .012)], lm, 96, root, sharp=50)
    for z in (.12, .86): lathe('s', [(rr(h * z) + .0006, h * z), (rr(h * (z + .02)) + .0006, h * (z + .02))], sl, 96, root)
    # curved logo decal
    i = bpy.data.images.load(P + 'assets/logo_orange.png', check_existing=True); H = h * .42; W = H * i.size[0] / i.size[1]; n = 25; v = []; uv = []
    for j in range(2):
        z = h * .28 + H * j
        for k in range(n):
            t = k / (n - 1); a = -pi / 2 + (t - .5) * W / rr(h * .5); q = rr(z) + .0008; v.append((q * math.cos(a), q * math.sin(a), z)); uv.append((t, j))
    mesh('dec', v, grid_faces(2, n, wrap_k=False), decal_mat('logo_orange.png', emit=.15), True, root, uv=uv)
    return root


def fries(parent=None, seed=2):
    rnd = random.Random(seed); root = empty('fries', parent=parent)
    fm = mat('fry', rough=.42, coat=.2, sss=.3, ssr=(1, .6, .2), sscale=.008, noisecol=(40, [(.3, (.62, .27, .03)), (.6, (.88, .56, .13))]), bump=(120, .3, .002), coord='Generated')
    for i in range(16):
        l = rnd.uniform(.06, .1); a = rnd.uniform(0, 6.28); q = rnd.uniform(0, .05)
        box('f', (.0085, .0085, l), fm, (q * math.cos(a), q * math.sin(a), rnd.uniform(-.04, .04)), (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), rnd.uniform(0, 3)), .0015, 2, root)
    return root


# ---------- motorcycle ----------
def motorcycle():
    """x forward, wheels on z=0. returns root, front wheel, rear wheel, headlight emission material, lid etc."""
    root = empty('moto'); B = {}
    blk = mat('mblk', (.008, .008, .009), .28, coat=1, coat_rough=.03)
    satin = mat('satin', (.018, .018, .02), .42, metal=.7); alu = mat('alu', (.45, .45, .47), .3, metal=1, bump=(500, .06, .0004))
    chrome = mat('chrome', (.8, .8, .82), .08, metal=1); rub = mat('rub', (.012, .012, .012), .72, bump=(350, .3, .0008))
    org = mat('morg', ORANGE, .22, coat=1); lea = mat('lea', (.014, .012, .011), .5, bump=(420, .55, .0012)); gold = mat('gold', (.75, .33, .06), .22, metal=1)
    R = .31; WB = .70
    def wheel(x, w, name):
        e = empty(name, (x, 0, R), root)
        pr = []
        for a in np.linspace(-1.35, 1.35, 23): pr.append((R - w * .52 + w * .52 * math.cos(a), w * .52 * math.sin(a) * 1.05))
        pr = [(R - .1 * 1, -w * .40)] + pr + [(R - .1, w * .40)]
        lathe('tire', pr, rub, 128, e, axis='y', sharp=0)
        # tread sipes
        tb = box('tb', (.05, w * .3, .004), mat('sipe', (.002, .002, .002), .9), bevel=0, parent=e); tb.scale = (0, 0, 0)
        for i in range(48):
            a = 2 * pi * i / 48
            for s in (-1, 1):
                aa = a + (.065 if s > 0 else 0); rr = R - .0062
                o = inst(tb, (rr * math.cos(aa), s * w * .22, rr * math.sin(aa)), (0, -aa + pi / 2, 0), (.16, 1, 1), e); o.rotation_euler = (s * -.38, -aa + pi / 2, s * .55)
        lathe('rim', [(R - .098, -w * .43), (R - .088, -w * .45), (R - .083, -w * .40), (R - .1, -w * .33), (R - .115, -w * .2), (R - .118, 0), (R - .115, w * .2), (R - .1, w * .33), (R - .083, w * .40), (R - .088, w * .45), (R - .098, w * .43), (R - .112, w * .3), (R - .128, 0), (R - .112, -w * .3)], blk, 128, e, closed=True, axis='y')
        for s in (-1, 1): lathe('pin', [(R - .0865 + .0014 * math.cos(q), s * w * .449 + .0014 * math.sin(q)) for q in np.linspace(0, 2 * pi, 7)[:-1]], org, 128, e, closed=True, axis='y')
        for i in range(5):
            for s in (-1, 1):
                a = 2 * pi * i / 5 + s * .13; b = 2 * pi * i / 5 + s * .2; p0 = Vector((.035 * math.cos(b), 0, .035 * math.sin(b))); p1 = Vector(((R - .115) * math.cos(a), 0, (R - .115) * math.sin(a)))
                d = p1 - p0; o = box('spk', (d.length + .01, w * .26, .016), blk, (p0 + p1) / 2, (0, -math.atan2(d.z, d.x), 0), .005, 3, e)
        lathe('hub', [(.001, -w * .62), (.014, -w * .62), (.018, -w * .55), (.03, -w * .5), (.036, -w * .3), (.04, 0), (.036, w * .3), (.03, w * .5), (.018, w * .55), (.014, w * .62), (.001, w * .62)], alu, 64, e, axis='y')
        for s in ((-1, 1) if x > 0 else (-1,)):
            Rd = .135 if x > 0 else .11; holes = []
            for k in range(3):
                for i in range(18):
                    a = 2 * pi * i / 18 + k * .13; q = Rd - .012 - k * .0125; holes.append((q * math.cos(a), q * math.sin(a), .0036))
            d = holed_disc('disc', Rd, Rd - .046, holes, .004, alu, e); d.rotation_euler = (pi / 2, 0, 0); d.location = (0, s * w * .62, 0)
            for i in range(6):
                a = 2 * pi * i / 6; o = box('car', (.05, .005, .014), org if x > 0 else satin, ((Rd - .062) * math.cos(a), s * w * .62, (Rd - .062) * math.sin(a)), (0, -a, 0), .002, 2, e)
            lathe('carr', [(Rd - .088, s * w * .62 - .003), (Rd - .076, s * w * .62 - .003), (Rd - .076, s * w * .62 + .003), (Rd - .088, s * w * .62 + .003)], satin, 64, e, closed=True, axis='y')
        return e
    B['fw'] = wheel(WB, .115, 'fw'); B['rw'] = wheel(-WB, .15, 'rw')
    # front end
    ax = Vector((WB, 0, R)); hd = Vector((.405, 0, .965)); d = (hd - ax).normalized()
    for s in (-1, 1):
        y = s * .098; o = Vector((0, y, 0))
        tube('fk1', [ax + o - d * .03, ax + o + d * .30], .0225, satin, root, smooth=False); tube('fk2', [ax + o + d * .29, hd + o + d * .02], .0185, gold, root, smooth=False)
        tube('fkc', [ax + o + d * .28, ax + o + d * .31], .0245, blk, root, smooth=False)
        box('cal', (.05, .035, .085), org, ax + Vector((-.115, s * .078, .045)), (0, .25, 0), .01, 3, root)
        tube('cb', [ax + o * 1.0 + d * .05, ax + Vector((-.1, s * .082, .05))], .011, satin, root, smooth=False)
        tube('hose', [ax + Vector((-.12, s * .085, .1)), ax + Vector((-.13, s * .12, .28)), hd + Vector((.06, s * .09, -.05))], .0035, rub, root)
    for t in (.40, .66):
        c = ax.lerp(hd, .62 if t < .5 else .97); box('tri', (.07, .25, .03), satin, c - d * 0, (0, math.atan2(-d.x, d.z), 0), .009, 3, root)
    tube('stem', [ax.lerp(hd, .6) - Vector((.03, 0, 0)), hd - Vector((.03, 0, 0))], .026, satin, root, smooth=False)
    # fender front
    v = []; n = 28; k = 9
    for i in range(n):
        a = lerp(.35, 2.35, i / (n - 1));
        for j in range(k):
            u = j / (k - 1) * 2 - 1; q = R + .022 - .028 * u * u * 1; wd = .066 * min(1, .35 + 2.2 * min(i, n - 1 - i) / n)
            v.append((WB + q * math.cos(a), u * wd, R + q * math.sin(a)))
    f = mesh('ff', v, grid_faces(n, k, wrap_k=False), blk, True, root, 1); so = f.modifiers.new('s', 'SOLIDIFY'); so.thickness = .004
    # headlight
    hl = empty('hl', (.525, 0, .865), root); hl.rotation_euler = (0, .06, 0); B['hl'] = hl
    lathe('hb', [(.001, -.10), (.045, -.095), (.075, -.07), (.092, -.03), (.096, 0), (.096, .014), (.09, .018), (.086, .014)], blk, 96, hl, axis='x')
    lathe('hr', [(.086, .014), (.07, -.02), (.04, -.045), (.001, -.05)], mat('refl', (.03, .03, .03), .15, metal=1), 96, hl, axis='x')
    B['drl'] = emis('drl', (1, .82, .62), 0); lathe('ring', [(.079 + .0045 * math.cos(q), .008 + .0045 * math.sin(q)) for q in np.linspace(0, 2 * pi, 9)[:-1]], B['drl'], 96, hl, closed=True, axis='x')
    B['beam'] = emis('beam', (1, .9, .78), 0)
    lathe('proj', [(.001, .012), (.018, .009), (.03, 0), (.036, -.012)], mat('lens', (1, 1, 1), .02, trans=1), 64, hl, axis='x')
    lathe('bulb', [(.001, -.02), (.026, -.022), (.03, -.03)], B['beam'], 48, hl, axis='x')
    lathe('pr', [(.036, -.014), (.041, -.002), (.044, -.014)], chrome, 64, hl, axis='x')
    lathe('gl', [(.001, .026), (.05, .024), (.086, .017)], mat('hg', (1, 1, 1), .0, trans=1, ior=1.12), 96, hl, axis='x')
    # gauge, bars
    g = lathe('ga', [(.001, 0), (.04, 0), (.045, .01), (.045, .03), (.041, .034), (.001, .032)], blk, 64, root); g.location = (.46, 0, 1.0); g.rotation_euler = (0, -.5, 0)
    tube('bar', [(.33, -.37, 1.045), (.36, -.27, 1.055), (.40, -.10, 1.0), (.40, .10, 1.0), (.36, .27, 1.055), (.33, .37, 1.045)], .011, satin, root)
    for s in (-1, 1):
        tube('grip', [(.352, s * .29, 1.054), (.328, s * .40, 1.043)], .0165, rub, root, smooth=False); box('perch', (.035, .035, .03), satin, (.367, s * .262, 1.056), (0, 0, 0), .006, 3, root)
        tube('lev', [(.385, s * .265, 1.05), (.41, s * .32, 1.045), (.385, s * .41, 1.035)], .0045, alu, root)
        tube('mst', [(.36, s * .25, 1.06), (.35, s * .30, 1.14), (.34, s * .35, 1.17)], .0055, satin, root)
        o = lathe('mir', [(.001, 0), (.046, 0), (.05, .004), (.046, .013), (.001, .017)], blk, 64, root, axis='x'); o.location = (.335, s * .39, 1.18); o.rotation_euler = (0, .1, s * -.12);
        o = tube('ind', [(.47, s * .11, .86), (.47, s * .165, .86)], .006, satin, root, smooth=False); o = sphere('indl', .018, mat('amb', (.9, .25, .01), .1, coat=1, emit=(1, .2, .01), es=.4), root, 12, 16); o.location = (.475, s * .175, .86); o.scale = (1.5, .7, .8)
    # tank / seat / tail
    loft('tank', [(-.115, .80, .05, .04, 2.2), (-.10, .812, .095, .075, 2.3), (-.02, .845, .125, .098, 2.5), (.08, .872, .152, .112, 2.7), (.17, .885, .163, .115, 2.8), (.26, .885, .155, .108, 2.7), (.33, .876, .125, .09, 2.5), (.365, .865, .08, .06, 2.2), (.37, .862, .05, .04, 2)], blk, root, 40, 2)
    cap = lathe('cap', [(.001, .012), (.026, .012), (.032, .008), (.034, 0)], chrome, 48, root); cap.location = (.17, 0, .999)
    for s in (-1, 1):
        dl = decal('mark_orange.png', .10, decal_mat('mark_orange.png', emit=.35), (.13, s * .1665, .90), (pi / 2, 0, 0 if s < 0 else pi), root)
        sw = dl.modifiers.new('sub', 'SUBSURF'); sw.subdivision_type = 'SIMPLE'; sw.levels = sw.render_levels = 5
        q = dl.modifiers.new('sh', 'SHRINKWRAP'); q.target = bpy.data.objects['tank']; q.offset = .0012; q.wrap_method = 'NEAREST_SURFACEPOINT'
        tube('tline', [(-.09, s * .088, .765), (.02, s * .134, .782), (.16, s * .157, .79), (.3, s * .138, .795)], .0028, org, root)
    loft('seat', [(-.62, .868, .06, .02, 2.4), (-.60, .866, .1, .034, 2.8), (-.48, .856, .118, .042, 3), (-.33, .838, .125, .046, 3), (-.2, .822, .118, .048, 3), (-.1, .822, .095, .045, 2.6), (-.075, .826, .06, .028, 2.2)], lea, root, 32, 2)
    for x in np.linspace(-.5, -.2, 7): tube('st', [(x, -.11, .868 + (x + .35) * -.12), (x, -.06, .899 + (x + .35) * -.12), (x, 0, .9035 + (x + .35) * -.12), (x, .06, .899 + (x + .35) * -.12), (x, .11, .868 + (x + .35) * -.12)], .0018, org if x > 9 else rub, root)
    loft('tail', [(-.70, .835, .05, .016, 2.4), (-.66, .83, .085, .028, 2.6), (-.4, .79, .1, .032, 2.8), (-.12, .77, .09, .035, 2.6), (-.08, .77, .05, .02, 2.2)], blk, root, 32, 2)
    box('tl', (.012, .12, .018), emis('tl', (1, .02, .005), 6), (-.712, 0, .834), bevel=.005, parent=root)
    tube('fend', [(-.68, 0, .81), (-.85, 0, .72), (-.93, 0, .62)], .012, satin, root); box('plh', (.006, .16, .1), satin, (-.945, 0, .57), (0, -.25, 0), .004, 2, root)
    # frame
    for s in (-1, 1):
        y = s * .075
        tube('fr1', [(.37, s * .03, .87), (.2, s * .09, .77), (-.05, s * .11, .72), (-.22, s * .11, .60), (-.24, s * .10, .40)], .017, satin, root)
        tube('fr2', [(.385, s * .03, .80), (.30, y, .60), (.23, y, .36), (.10, y, .25), (-.15, y, .25), (-.24, s * .10, .36)], .015, satin, root)
        tube('fr3', [(-.12, s * .1, .70), (-.4, s * .095, .76), (-.68, s * .08, .81)], .011, satin, root); tube('fr4', [(-.22, s * .1, .56), (-.45, s * .1, .74)], .009, satin, root, smooth=False)
        box('swa', (.50, .026, .05), satin, (-.46, s * .112, .335), (0, -.09, 0), .009, 3, root); box('axb', (.06, .012, .04), alu, (-.70, s * .128, .312), (0, 0, 0), .006, 3, root)
        tube('peg', [(-.2, s * .12, .33), (-.2, s * .21, .33)], .011, alu, root, smooth=False)
        # shocks
        a, b = Vector((-.62, s * .135, .39)), Vector((-.49, s * .125, .74)); u = (b - a); L = u.length; q = u.to_track_quat('Z', 'Y')
        tube('sh', [a, b], .011, chrome, root, smooth=False); tube('sh2', [a.lerp(b, .62), b], .021, blk, root, smooth=False)
        tube('spr', [a + q @ Vector((.025 * math.cos(t * 2 * pi), .025 * math.sin(t * 2 * pi), L * (.1 + .72 * t / 9))) for t in np.linspace(0, 9, 90)], .0048, org, root, res=4)
    # engine
    loft('case', [(-.21, .37, .05, .07, 3), (-.19, .37, .1, .1, 3.5), (-.05, .37, .125, .118, 4), (.12, .36, .125, .105, 4), (.2, .35, .1, .08, 3.5), (.215, .35, .05, .05, 3)], satin, root, 32, 2)
    for s, (x, z, r) in ((-1, (.09, .365, .088)), (-1, (-.10, .385, .066)), (1, (.08, .365, .085)), (1, (-.11, .36, .05))):
        o = lathe('cov', [(.001, .028), (r * .55, .028), (r * .62, .022), (r * .86, .02), (r * .95, .012), (r, 0), (r, -.03)], satin if r < .08 else blk, 72, root, axis='y'); o.location = (x, s * .122, z); o.scale.y = s
        o = lathe('covr', [(r * .58 + .002 * math.cos(q), .0285 + .002 * math.sin(q)) for q in np.linspace(0, 2 * pi, 7)[:-1]], org, 72, root, closed=True, axis='y'); o.location = (x, s * .122, z); o.scale.y = s
        for i in range(8):
            a = i * pi / 4 + .3; b = lathe('bolt', [(.001, .0265), (.005, .0265), (.0056, .025), (.0056, .012)], chrome, 6, root, axis='y', smooth=False); b.location = (x + r * .76 * math.cos(a), s * .122, z + r * .76 * math.sin(a)); b.scale.y = s
    cy = empty('cyl', (.10, 0, .46), root); cy.rotation_euler = (0, .28, 0)
    for i in range(11): box('fin', (.155 - .004 * abs(i - 5), .19 - .003 * abs(i - 5), .0055), alu, (0, 0, .012 + i * .0135), bevel=.002, seg=2, parent=cy)
    box('cb', (.115, .145, .16), satin, (0, 0, .08), bevel=.01, parent=cy); box('head', (.15, .185, .065), blk, (0, 0, .19), bevel=.016, seg=4, parent=cy); box('hcap', (.125, .15, .03), satin, (0, 0, .232), bevel=.01, parent=cy)
    for s in (-1, 1):
        o = lathe('hc', [(.001, .008), (.02, .008), (.024, .003), (.024, -.01)], org, 48, cy, axis='y'); o.location = (0, s * .092, .19); o.scale.y = s
    tube('intk', [(.08, 0, .66), (-.02, 0, .70), (-.07, 0, .70)], .025, rub, root); lathe('carb', [(.001, -.03), (.03, -.03), (.03, .03), (.001, .03)], alu, 32, root).location = (-.03, 0, .67)
    side = loft('sp', [(-.36, .62, .06, .02, 2.5), (-.33, .625, .112, .06, 3), (-.2, .635, .122, .08, 3.2), (-.1, .65, .11, .06, 3), (-.08, .655, .06, .03, 2.4)], blk, root, 32, 2)
    tube('exh', [(.17, -.03, .655), (.27, -.045, .62), (.315, -.07, .50), (.27, -.10, .33), (.10, -.135, .235), (-.15, -.16, .24), (-.33, -.185, .29)], .021, mat('exhm', (.38, .25, .17), .16, metal=1), root)
    mu = lathe('muf', [(.001, -.21), (.028, -.21), (.033, -.205), (.05, -.17), (.052, .13), (.047, .16), (.034, .178), (.03, .175), (.028, .13), (.001, .12)], satin, 64, root, axis='x'); mu.location = (-.52, -.195, .365); mu.rotation_euler = (0, .36, .0); mu.scale.x = -1
    o = lathe('mufr', [(.0535 + .002 * math.cos(q), .1 + .004 * math.sin(q)) for q in np.linspace(0, 2 * pi, 7)[:-1]], org, 64, root, closed=True, axis='x'); o.location = mu.location; o.rotation_euler = mu.rotation_euler; o.scale.x = -1
    # chain
    ch = box('lk', (.013, .006, .009), alu, bevel=.002, seg=2, parent=root); ch.scale = (0, 0, 0)
    for zz, za in ((.355, .415), (.262, .325)):
        for i in range(42): t = i / 41; inst(ch, (lerp(-.70, -.16, t), .10, lerp(zz + 0, za, t)), (0, -.11, 0), (1, 1, 1) if i % 2 else (1, .6, 1.2), root)
    lathe('spk', [(.03, -.003), (.095, -.003), (.095, .003), (.03, .003)], alu, 64, B['rw'], closed=True, axis='y').location.y = .10
    # rack + branded box
    for s in (-1, 1): tube('rk', [(-.42, s * .1, .885), (-.62, s * .12, .905), (-.92, s * .12, .905)], .009, satin, root)
    bx, lid, h = brand_box(.40, root); bx.location = (-.735, 0, .915); bx.rotation_euler.z = 0; B['box'] = bx; B['lid'] = lid
    return root, B


def studio_floor(rough=.12, size=30, col=(.006, .006, .006), wet=True):
    m = mat('floor', col, rough, coat=.3, bump=(1.2, .05, .02) if wet else None, rough_noise=(1.3, .05, .3, .4, .62) if wet else None)
    return mesh('floor', [(-size, -size, 0), (size, -size, 0), (size, size, 0), (-size, size, 0)], [(0, 1, 2, 3)], m, False)


def smoke_card(loc, w, h, col, dens, seed=0, scale=3, rot=(pi / 2, 0, 0), emit=0):
    """camera-facing wisps: soft noise alpha, emission only (cheap haze)."""
    m = bpy.data.materials.new('smk'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); L = t.links
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = 1.2
    mp.inputs['Location'].default_value = (seed, seed * 2, seed * 3); L.new(tc.outputs['UV'], mp.inputs[0]); L.new(mp.outputs[0], n.inputs[0])
    g = N.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; m2 = N.new('ShaderNodeMapping'); m2.inputs['Location'].default_value = (-1, -1, 0); m2.inputs['Scale'].default_value = (2, 2, 1); L.new(tc.outputs['UV'], m2.inputs[0]); L.new(m2.outputs[0], g.inputs[0])
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .42; r.inputs['From Max'].default_value = .85; L.new(n.outputs[0], r.inputs[0])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; L.new(r.outputs[0], a.inputs[0]); L.new(g.outputs[1], a.inputs[1])
    b = N.new('ShaderNodeMath'); b.operation = 'MULTIPLY'; b.inputs[1].default_value = dens; L.new(a.outputs[0], b.inputs[0])
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); L.new(b.outputs[0], e.inputs[1]); tr = N.new('ShaderNodeBsdfTransparent'); ad = N.new('ShaderNodeAddShader'); o = N.new('ShaderNodeOutputMaterial')
    L.new(e.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], o.inputs[0])
    q = mesh('smk', [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)], m, False, None, 0, [(0, 0), (1, 0), (1, 1), (0, 1)])
    q.location = loc; q.rotation_euler = rot; q.visible_shadow = False; q.visible_diffuse = False; q.visible_glossy = False
    return q, mp
