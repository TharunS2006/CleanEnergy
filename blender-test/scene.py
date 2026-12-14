"""6 s vertical 3D shot for Shorts: camera flies down the feed tunnel to the figure.
Run: .venv/bin/python scene.py [--frame N] [--res 0.5]"""
import bpy, math, random, sys
from mathutils import Vector
args = sys.argv[1:]
FRAME = int(args[args.index("--frame")+1]) if "--frame" in args else None
RES = float(args[args.index("--res")+1]) if "--res" in args else 1.0
SAMPLES = int(args[args.index("--samples")+1]) if "--samples" in args else 24
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
FPS, SECS = 24, 6
sc.frame_start, sc.frame_end = 1, FPS*SECS
sc.render.fps = FPS
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.cycles.volume_bounces = 0
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(RES*100)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"

def mat(name, color=(0.02,0.022,0.03,1), emit=None, strength=0.0, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = strength
    return m
WALL = mat("wall", (0.035,0.042,0.055,1)); WALL2 = mat("wall2", (0.022,0.026,0.034,1))
FIG = mat("fig", (0.004,0.004,0.006,1), rough=0.6)
CARD = mat("card", (0.3,0.9,1,1), emit=(0.35,0.92,1,1), strength=4.0)
CARD2 = mat("card2", (0.3,0.9,1,1), emit=(0.25,0.75,0.9,1), strength=1.6)
CYAN = mat("cyan", (0,0.9,1,1), emit=(0,0.9,1,1), strength=18.0)

def box(loc, size, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0]/2, size[1]/2, size[2]/2); o.data.materials.append(m); return o

# world: deep charcoal + thin volumetric fog
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.006,0.007,0.01,1)
vol = w.node_tree.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.012
vol.inputs["Color"].default_value = (0.55,0.75,0.85,1)
w.node_tree.links.new(vol.outputs["Volume"], w.node_tree.nodes["World Output"].inputs["Volume"])
sc.cycles.volume_step_rate = 4.0; sc.cycles.volume_max_steps = 64

# floor + Monument-Valley-ish walls of stacked blocks
box((0,-20,-0.5), (40,120,1), WALL2)
for side in (-1, 1):
    y = -70
    while y < 15:
        d = random.uniform(3,7); h = random.uniform(10,38); x = side*random.uniform(6.5,8.5)
        box((x, y+d/2, h/2), (random.uniform(2,5), d, h), WALL if random.random()<0.6 else WALL2)
        if random.random() < 0.5:   # ledges / stairs
            for s in range(6):
                box((side*(5.2), y+s*0.6, s*0.45+random.uniform(2,10)), (1.4,0.6,0.45), WALL)
        y += d
box((0, 16, 15), (20, 2, 30), WALL2)  # far wall

# glowing feed cards
cards = []
for i in range(170):
    x = random.uniform(-4.8, 4.8); y = random.uniform(-62, 12); z = random.uniform(1.0, 26)
    if abs(x) < 1.3 and y > -8 and z < 5: x += 2.6 if x >= 0 else -2.6   # keep space around the figure
    sz = random.uniform(0.7, 1.5)
    c = box((x,y,z), (sz, 0.05, sz*1.65), CARD if random.random()<0.75 else CARD2,
            rot=(math.radians(random.uniform(-15,15)), 0, math.radians(random.uniform(-25,25))))
    cards.append(c)
    # each card drifts down and turns a little over the shot
    c.keyframe_insert("location", frame=1); c.keyframe_insert("rotation_euler", frame=1)
    c.location.z -= random.uniform(1.5, 4.0); c.rotation_euler.z += math.radians(random.uniform(-20,20))
    c.keyframe_insert("location", frame=FPS*SECS); c.keyframe_insert("rotation_euler", frame=FPS*SECS)

# the figure (back to camera), hood, glowing headphones, phone glow
def cyl(loc, r, depth, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=24)
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def sph(loc, r, m, scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=16)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
FX, FY = 0, 0
cyl((FX-0.13,FY,0.45), 0.1, 0.9, FIG); cyl((FX+0.13,FY,0.45), 0.1, 0.9, FIG)            # legs
sph((FX,FY,1.25), 0.33, FIG, scale=(1,0.7,1.35))                                         # hoodie torso
cyl((FX-0.38,FY,1.2), 0.08, 0.75, FIG, rot=(0,math.radians(8),0)); cyl((FX+0.36,FY-0.12,1.25), 0.08, 0.7, FIG, rot=(math.radians(-35),0,0))
sph((FX,FY,1.92), 0.2, FIG, scale=(1,1,1.15)); sph((FX,FY+0.04,1.86), 0.25, FIG, scale=(1,0.95,1.05))  # head + hood
bpy.ops.mesh.primitive_torus_add(location=(FX,FY,1.98), rotation=(0,math.radians(90),math.radians(90)), major_radius=0.25, minor_radius=0.025)
bpy.context.object.data.materials.append(CYAN)
cyl((FX-0.26,FY,1.92), 0.075, 0.06, CYAN, rot=(0,math.radians(90),0)); cyl((FX+0.26,FY,1.92), 0.075, 0.06, CYAN, rot=(0,math.radians(90),0))
bpy.ops.object.light_add(type="POINT", location=(FX+0.25,FY-0.45,1.35)); L = bpy.context.object
L.data.energy = 60; L.data.color = (0.2,0.85,1); L.data.shadow_soft_size = 0.2

# light shaft from above + a soft fill
bpy.ops.object.light_add(type="SPOT", location=(0,4,30), rotation=(math.radians(-8),0,0)); S = bpy.context.object
S.data.energy = 25000; S.data.color = (0.3,0.85,1); S.data.spot_size = math.radians(30); S.data.spot_blend = 0.6
bpy.ops.object.light_add(type="AREA", location=(0,-30,30)); A = bpy.context.object; A.data.energy = 3000; A.data.size = 30; A.data.color = (0.5,0.7,0.9)

# camera: flies from high in the tunnel down to an over-the-shoulder view
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 22
bpy.ops.object.empty_add(location=(0,2,2.6)); tgt = bpy.context.object
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
for f, loc, tloc in [(1, (1.5,-58,16), (0,-20,8)), (int(FPS*SECS*0.55), (0.6,-18,6), (0,0,3.5)), (FPS*SECS, (0.55,-3.2,2.25), (0,4,3.2))]:
    cam.location = loc; cam.keyframe_insert("location", frame=f); tgt.location = tloc; tgt.keyframe_insert("location", frame=f)
for o in (cam, tgt):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "BEZIER"; k.easing = "EASE_IN_OUT"

# compositor bloom
sc.use_nodes = True; nt = sc.node_tree; rl = nt.nodes["Render Layers"]; comp = nt.nodes["Composite"]
g = nt.nodes.new("CompositorNodeGlare"); g.glare_type = "FOG_GLOW"; g.quality = "HIGH"; g.threshold = 0.6; g.size = 8; g.mix = 0.15
nt.links.new(rl.outputs["Image"], g.inputs["Image"]); nt.links.new(g.outputs["Image"], comp.inputs["Image"])

sc.render.image_settings.file_format = "PNG"
if FRAME:
    sc.frame_set(FRAME); sc.render.filepath = f"//frames_test/f{FRAME:04d}.png"; bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = "//frames/f"; bpy.ops.render.render(animation=True)
