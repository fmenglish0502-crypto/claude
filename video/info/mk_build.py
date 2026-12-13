"""[정보] 새 편 장면 파일 만들기: build_ep05.py 틀 + 장면 조각(scenes/epNN.py) → build_epNN.py

사용법: python3 mk_build.py <편번호> "<제목 줄>" <첫 지도 x> <첫 지도 y> <첫 배율>
  scenes/epNN.py 맨 위 주석에 KEY = [...], TICK = "..." 를 둘 수 있음(없으면 기본값).
"""
import re
import sys

N = int(sys.argv[1])
TITLE = sys.argv[2]
MX, MY, MS = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
s = open("build_ep05.py", encoding="utf-8").read()
sc = open(f"scenes/ep{N:02d}.py", encoding="utf-8").read()
common = open("scenes/common.py", encoding="utf-8").read()
a = s.index('R = MAP["routes"]')
b = s.index("svg_map = (")
s = s[:a] + common + "\n" + sc + "\n" + s[b:]
s = s.replace("[정보] 5편 「러시아·우크라이나, 성탄절 전에 끝날까」", f"[정보] {N}편 「{TITLE}」")
key = re.search(r"^KEY5 = (\[.*?\])$", sc, re.M)
if key:
    i = s.index("KEY = [")
    j = s.index("]", i)
    s = s[:i] + "KEY = " + key.group(1)[1:-1].join("[]") + s[j + 1:]
s = s.replace("5편 · 러·우 전쟁, 성탄절 전에 끝날까", f"{N}편 · {TITLE}")
s = s.replace('gsap.set("#map",{{x:{540 - 1800*1.15:.1f},y:{450 - 760*1.15:.1f},scale:1.15}});',
              f'gsap.set("#map",{{{{x:{540 - MX * MS:.1f},y:{450 - MY * MS:.1f},scale:{MS}}}}});')
i = s.index("TICK = (")
j = s.index("\n", i)
s = s[:i] + "TICK = (TICK_TEXT * 6)" + s[j:]
css = open("scenes/common.css", encoding="utf-8").read()
s = s.replace(".cap{position:absolute", css + "\n.cap{position:absolute", 1)
s = s.replace('FMT = """', 'FMT = """\nfunction F_eokd(v){return Math.round(v).toLocaleString(\'ko-KR\')+\'억 달러\'}\n'
              'function F_jop(v){return Math.round(v)+\'조\'}\nfunction F_jo2(v){return v.toFixed(2)+\'조\'}\n'
              'function F_usd(v){return Math.round(v).toLocaleString(\'en-US\')+\'달러\'}\n'
              'function F_p1(v){return v.toFixed(1)+\'%\'}\nfunction F_p2(v){return v.toFixed(2)+\'%\'}\n', 1)
open(f"build_ep{N:02d}.py", "w", encoding="utf-8").write(s)
print("ok", f"build_ep{N:02d}.py")
