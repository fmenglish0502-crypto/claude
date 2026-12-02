# 컷마다 카메라 각도가 적혀 있는지, 한쪽(오른쪽)으로 몰리지 않았는지 점검한다.
#   python3 angle_check.py 06 07 ...   (아무것도 안 주면 전부)
import re, sys, glob, os, importlib.util
from collections import Counter
KINDS = [("정면", r"front view|frontal|facing the camera|symmetrical"),
         ("왼쪽", r"turned to the LEFT|facing LEFT"),
         ("오른쪽", r"turned to the RIGHT|facing RIGHT"),
         ("옆모습", r"profile|side view|split framing|seen from the side"),
         ("위에서", r"high angle|from above|overhead"),
         ("아래서", r"low angle|from below"),
         ("뒷모습", r"from behind|back view"),
         ("어깨 너머", r"over-the-shoulder|over the shoulder|over his shoulder|over her shoulder"),
         ("넓게", r"wide shot|wide lonely shot|establishing")]
PEOPLE = re.compile(r"\{[TJDYSHMFU]\}")

def load(ep):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"ep{ep}.py")
    s = importlib.util.spec_from_file_location("e", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m

def check(ep):
    m = load(ep); extra = getattr(m, "EXTRA", {})
    cnt, missing = Counter(), []
    for c in m.CUTS:
        if not isinstance(c[0], int) or not c[4]:
            continue
        txt = c[4] + extra.get(c[0], "")
        if not PEOPLE.search(txt) or re.search(r"no faces?\b|no people", txt, re.I):
            continue
        found = [k for k, rx in KINDS if re.search(rx, txt, re.I)]
        if not found:
            missing.append(c[0])
        cnt.update(found)
    return cnt, missing

eps = sys.argv[1:] or sorted(os.path.basename(p)[2:-3] for p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep[0-9]*.py")))
for e in eps:
    cnt, miss = check(e)
    print(e, "각도 없음:", miss, "|", dict(cnt))
