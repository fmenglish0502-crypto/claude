"""블렌더 3D 블록 캐릭터 시험판 (10초): 교실에서 두 아이가 말다툼.
직접 만든 블록 캐릭터(로블록스 자산 안 씀). bpy(파이썬용 블렌더)로 실행.

사용법: python3.11 block_test.py <출력폴더> [엔진 CYCLES|EEVEE] [프레임 범위 예: 1-240] [해상도 배율 0.5]
결과: <출력폴더>/f_0001.png ... → ffmpeg로 묶기
"""
import math
import os
import sys

import bpy

OUT = sys.argv[1]
ENGINE = sys.argv[2] if len(sys.argv) > 2 else "CYCLES"
RANGE = sys.argv[3] if len(sys.argv) > 3 else "1-240"
SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
FPS = 24

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, 240


def mat(name, rgb, rough=0.55, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def hexc(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x ** 2.2 for x in c)  # sRGB → linear


def box(name, size, loc, m, parent=None, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc
    if bevel:
        mod = o.modifiers.new("bev", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
        o.location = loc
    return o


def sphere(name, r, loc, m, parent, squash=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    o = bpy.context.object
    o.name = name
    o.scale = squash
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    o.parent = parent
    o.location = loc
    return o


def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None)
    sc.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    return o


SKIN = mat("skin", hexc("#f5c99b"), 0.6)
BLACK = mat("black", hexc("#1a1a1a"), 0.3)
WHITE = mat("white", (1, 1, 1), 0.2)
MOUTH = mat("mouth", hexc("#7a2a2a"), 0.5)
BLUSH = mat("blush", hexc("#ff8f8f"), 0.7)


def character(name, x, face_left, shirt, pants, hair, girl=False):
    """R6 비슷한 비율의 블록 아이. 관절은 빈 객체(empty)라 돌려서 포즈를 만든다."""
    root = empty(name, (x, 0, 0))
    root.rotation_euler[2] = math.radians(-35 if face_left else 35)
    M_SH, M_PA, M_HA = mat(name + "_shirt", hexc(shirt)), mat(name + "_pants", hexc(pants)), mat(name + "_hair", hexc(hair), 0.7)
    hip = empty(name + "_hip", (0, 0, 1.0), root)
    for side, sx in (("L", 0.25), ("R", -0.25)):
        leg = empty(f"{name}_leg{side}", (sx, 0, 0), hip)
        box(f"{name}_legm{side}", (0.48, 0.5, 1.0), (0, 0, -0.5), M_PA, leg)
        box(f"{name}_shoe{side}", (0.5, 0.56, 0.16), (0, -0.03, -0.95), BLACK, leg, 0.04)
    torso = empty(name + "_torso", (0, 0, 0), hip)
    box(name + "_body", (1.0, 0.52, 1.0), (0, 0, 0.5), M_SH, torso)
    arms = {}
    for side, sx in (("L", 0.75), ("R", -0.75)):
        sh = empty(f"{name}_arm{side}", (sx, 0, 0.92), torso)
        box(f"{name}_sleeve{side}", (0.48, 0.5, 0.55), (0, 0, -0.26), M_SH, sh)
        box(f"{name}_hand{side}", (0.46, 0.48, 0.45), (0, 0, -0.75), SKIN, sh)
        arms[side] = sh
    neck = empty(name + "_neck", (0, 0, 1.0), torso)
    head = box(name + "_head", (0.95, 0.9, 0.85), (0, 0, 0.45), SKIN, neck, 0.18)
    # 얼굴(-Y가 앞)
    face = empty(name + "_face", (0, -0.46, 0.47), neck)
    eyes = []
    for ex in (0.2, -0.2):
        e = sphere(f"{name}_eye{ex}", 0.1, (ex, 0, 0.06), BLACK, face, (1, 0.35, 1.25))
        sphere(f"{name}_hl{ex}", 0.035, (ex - 0.03, -0.035, 0.11), WHITE, face, (1, 0.5, 1))
        eyes.append(e)
    brows = []
    for bx in (0.2, -0.2):
        b = box(f"{name}_brow{bx}", (0.2, 0.04, 0.045), (bx, 0, 0.24), BLACK, face, 0.01)
        brows.append(b)
    mouth = sphere(name + "_mouth", 0.09, (0, 0, -0.16), MOUTH, face, (1.4, 0.3, 0.35))
    for bx in (0.33, -0.33):
        sphere(f"{name}_blush{bx}", 0.06, (bx, 0.01, -0.07), BLUSH, face, (1.3, 0.2, 0.7))
    # 머리카락
    box(name + "_hairtop", (1.02, 0.97, 0.3), (0, 0.03, 0.85), M_HA, neck, 0.12)
    box(name + "_fringe", (1.0, 0.18, 0.22), (0, -0.42, 0.76), M_HA, neck, 0.06)
    if girl:
        box(name + "_hairback", (1.02, 0.3, 1.0), (0, 0.38, 0.35), M_HA, neck, 0.1)
        for hx in (0.52, -0.52):
            box(f"{name}_side{hx}", (0.14, 0.7, 0.75), (hx, 0.05, 0.45), M_HA, neck, 0.05)
    else:
        box(name + "_hairback", (1.02, 0.3, 0.5), (0, 0.38, 0.6), M_HA, neck, 0.1)
    return dict(root=root, hip=hip, torso=torso, neck=neck, arms=arms, eyes=eyes, brows=brows, mouth=mouth, head=head)


A = character("minji", -1.0, False, "#ffcf3f", "#3b4a8a", "#3a2418", girl=True)   # 따지는 아이
B = character("junho", 1.0, True, "#4aa3ff", "#2b2b2b", "#20160f")                 # 몰래 숙제 베낀 아이

# ── 교실 ──
FLOOR = mat("floor", hexc("#c79a6b"), 0.6)
WALL = mat("wall", hexc("#e8efe0"), 0.9)
BOARD = mat("board", hexc("#2f5a3c"), 0.8)
WOOD = mat("wood", hexc("#a06a3c"), 0.6)
METAL = mat("metal", hexc("#8a8f96"), 0.4)
SKY = mat("sky", hexc("#bfe3ff"), 0.5, emit=2.5)
box("floor", (20, 20, 0.2), (0, 2, -0.1), FLOOR, bevel=0)
box("wallback", (20, 0.3, 9), (0, 5.5, 4.5), WALL, bevel=0)
box("wallleft", (0.3, 20, 9), (-6.5, 2, 4.5), WALL, bevel=0)
box("board", (6, 0.1, 2.4), (0.5, 5.3, 3.4), BOARD, bevel=0.02)
box("boardframe", (6.3, 0.12, 0.15), (0.5, 5.32, 2.15), WOOD, bevel=0.02)
for wy in (0.5, 3.0):
    box(f"window{wy}", (0.12, 1.8, 2.0), (-6.33, wy, 3.6), SKY, bevel=0)
for dx, dy in ((-3.2, 2.6), (3.4, 2.6), (-3.6, -1.5)):
    box(f"desk{dx}{dy}", (1.6, 1.0, 0.1), (dx, dy, 1.2), WOOD, bevel=0.02)
    for lx in (-0.7, 0.7):
        for ly in (-0.4, 0.4):
            box(f"dleg{dx}{dy}{lx}{ly}", (0.08, 0.08, 1.15), (dx + lx, dy + ly, 0.6), METAL, bevel=0)
# 공책(소품: 폰에서 읽힐 크기)
NOTE = mat("note", hexc("#fff4c2"), 0.7)
note = box("notebook", (0.55, 0.05, 0.7), (0, 0, 0), NOTE, A["arms"]["R"], 0.02)
note.location = (0.05, -0.32, -0.95)

# ── 빛 ──
bpy.ops.object.light_add(type="SUN", location=(-5, -3, 8))
sun = bpy.context.object
sun.data.energy = 3.2
sun.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-40))
sun.data.color = (1.0, 0.96, 0.9)
bpy.ops.object.light_add(type="AREA", location=(0, -4, 5))
fill = bpy.context.object
fill.data.energy = 900
fill.data.size = 6
fill.rotation_euler = (math.radians(60), 0, 0)
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (*hexc("#dbe9f5"), 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.8


# ── 애니메이션 도우미 ──
def key(obj, path, frame, value, idx=None):
    if idx is None:
        setattr(obj, path, value)
        obj.keyframe_insert(path, frame=frame)
    else:
        getattr(obj, path)[idx] = value
        obj.keyframe_insert(path, index=idx, frame=frame)


def deg(d):
    return math.radians(d)


def breathe(c, phase):
    for f in range(1, 241, 6):
        t = f / FPS
        key(c["torso"], "scale", f, 1 + 0.018 * math.sin(2 * math.pi * 0.5 * t + phase), 2)
        key(c["neck"], "rotation_euler", f, deg(3 * math.sin(2 * math.pi * 0.35 * t + phase)), 1)


def expr(c, f, kind):
    """표정: normal / angry / shock / smirk / sad"""
    eye_z = {"normal": 1.25, "angry": 0.9, "shock": 1.7, "smirk": 0.8, "sad": 1.0}[kind]
    brow = {"normal": (0, 0.24), "angry": (22, 0.2), "shock": (0, 0.31), "smirk": (-10, 0.25), "sad": (-20, 0.27)}[kind]
    mouth = {"normal": (1.4, 0.35), "angry": (1.6, 0.6), "shock": (0.9, 1.6), "smirk": (1.8, 0.25), "sad": (1.0, 0.25)}[kind]
    for e in c["eyes"]:
        key(e, "scale", f, eye_z, 2)
    for i, b in enumerate(c["brows"]):
        sign = 1 if i == 0 else -1
        key(b, "rotation_euler", f, deg(brow[0]) * sign, 1)
        key(b, "location", f, brow[1], 2)
    key(c["mouth"], "scale", f, mouth[0], 0)
    key(c["mouth"], "scale", f, mouth[1], 2)


def talk(c, f0, f1):
    """대사 동안 입을 여닫음(약 8번/초)."""
    for f in range(f0, f1, 3):
        key(c["mouth"], "scale", f, 0.9 if (f // 3) % 2 else 0.3, 2)


breathe(A, 0)
breathe(B, 1.7)
# 시작 자세
for c in (A, B):
    expr(c, 1, "normal")
    for s in "LR":
        key(c["arms"][s], "rotation_euler", 1, 0, 0)
expr(B, 1, "smirk")

# 0~2초: 민지가 공책을 들이밀며 따짐
key(A["arms"]["R"], "rotation_euler", 6, deg(0), 0)
key(A["arms"]["R"], "rotation_euler", 14, deg(-55), 0)   # 공책 내밀기
key(A["arms"]["R"], "rotation_euler", 14, deg(20), 1)
expr(A, 10, "angry")
talk(A, 10, 44)
# 2~4초: 준호 능청 → 손 저으며 웃음
key(B["arms"]["R"], "rotation_euler", 48, 0, 0)
for i, f in enumerate(range(52, 92, 6)):
    key(B["arms"]["R"], "rotation_euler", f, deg(-95), 0)
    key(B["arms"]["R"], "rotation_euler", f, deg(18 if i % 2 else -18), 1)
talk(B, 50, 90)
# 4~6초: 민지가 가리키며 큰 소리
key(A["arms"]["L"], "rotation_euler", 96, 0, 0)
key(A["arms"]["L"], "rotation_euler", 96, 0, 1)
key(A["arms"]["L"], "rotation_euler", 102, deg(-85), 0)   # 준호 쪽(+x)으로 가리키기
key(A["arms"]["L"], "rotation_euler", 102, deg(-35), 1)
key(A["arms"]["R"], "rotation_euler", 96, deg(-55), 0)
key(A["arms"]["R"], "rotation_euler", 104, deg(-15), 0)
key(A["neck"], "location", 100, 1.0, 2)
key(A["neck"], "location", 104, 1.07, 2)
key(A["neck"], "location", 110, 1.0, 2)
talk(A, 98, 140)
# 6~8초: 준호 깜짝 놀람(양팔 위로, 펄쩍)
expr(B, 142, "shock")
for s in "LR":
    key(B["arms"][s], "rotation_euler", 142, 0, 0)
    key(B["arms"][s], "rotation_euler", 148, deg(-160), 0)
key(B["root"], "location", 142, 0, 2)
key(B["root"], "location", 148, 0.45, 2)
key(B["root"], "location", 156, 0, 2)
# 8~10초: 준호 시무룩, 민지 팔짱 낀 듯 의기양양
expr(B, 190, "sad")
for s in "LR":
    key(B["arms"][s], "rotation_euler", 186, deg(-160), 0)
    key(B["arms"][s], "rotation_euler", 196, deg(-10), 0)
key(B["neck"], "rotation_euler", 196, deg(18), 0)
expr(A, 190, "smirk")
key(A["arms"]["L"], "rotation_euler", 186, deg(-85), 0)
key(A["arms"]["L"], "rotation_euler", 196, deg(-10), 0)
key(A["arms"]["L"], "rotation_euler", 196, deg(0), 1)
talk(A, 200, 232)

# ── 카메라: 컷마다 다른 카메라(1~2초마다 컷) ──
def cam(name, loc, target, lens=35):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    c.name = name
    c.data.lens = lens
    t = empty(name + "_t", target)
    con = c.constraints.new("TRACK_TO")
    con.target = t
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    return c


shots = [
    (1, cam("wide", (0, -7.4, 2.5), (0, 0, 1.7), 30)),
    (44, cam("closeB", (-0.2, -4.6, 2.5), (0.9, 0, 2.0), 40)),
    (92, cam("closeA", (0.6, -4.8, 2.5), (-0.8, 0, 2.0), 38)),
    (140, cam("shockB", (-0.4, -4.2, 2.2), (1.0, 0, 2.2), 45)),
    (186, cam("wide2", (-2.5, -7.5, 3.2), (0.2, 0, 1.5), 32)),
]
for f, c in shots:
    mk = sc.timeline_markers.new(c.name, frame=f)
    mk.camera = c
sc.camera = shots[0][1]
# 놀라는 컷: 확 줌인 + 흔들림
sb = shots[3][1]
key(sb.data, "lens", 140, 38)
key(sb.data, "lens", 146, 58)
for f in range(146, 160, 2):
    key(sb, "location", f, -0.4 + (0.05 if f % 4 else -0.05), 0)
# 넓은 컷은 천천히 다가감
key(shots[0][1], "location", 1, -7.4, 1)
key(shots[0][1], "location", 43, -6.5, 1)
key(shots[4][1], "location", 186, -7.5, 1)
key(shots[4][1], "location", 240, -6.6, 1)

# ── 렌더 설정 ──
sc.render.resolution_x = int(1080 * SCALE)
sc.render.resolution_y = int(1920 * SCALE)
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass
if ENGINE == "EEVEE":
    sc.render.engine = "BLENDER_EEVEE"
else:
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 16
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
a, b = (int(x) for x in RANGE.split("-"))
sc.frame_start, sc.frame_end = a, b
sc.render.filepath = os.path.join(OUT, "f_")
os.makedirs(OUT, exist_ok=True)
bpy.ops.render.render(animation=True)
print("done", a, b)
