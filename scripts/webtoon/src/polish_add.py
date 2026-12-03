# polish.py에 MOOD/EXPR를 더하고 파일을 다시 쓴다.  사용: from polish_add import add; add(MOOD={...}, EXPR={...})
import importlib, os
HERE = os.path.dirname(os.path.abspath(__file__))

def add(MOOD=None, EXPR=None):
    import polish; importlib.reload(polish)
    for ep, v in (MOOD or {}).items():
        polish.MOOD[ep] = v
    for ep, d in (EXPR or {}).items():
        for n, t in d.items():
            polish.EXPR.setdefault(ep, {})[n] = polish.EXPR.get(ep, {}).get(n, "") + t
    src = open(os.path.join(HERE, "polish.py")).read()
    head = src.split("MOOD = {")[0]
    out = [head + "MOOD = {"]
    for ep in sorted(polish.MOOD):
        out.append(f' "{ep}": [' + ",\n        ".join(repr(x) for x in polish.MOOD[ep]) + "],")
    out.append("}\n\nEXPR = {")
    for ep in sorted(polish.EXPR):
        out.append(f' "{ep}": {{')
        for n in sorted(polish.EXPR[ep]):
            out.append(f"  {n}: {polish.EXPR[ep][n]!r},")
        out.append(" },")
    out.append("}")
    open(os.path.join(HERE, "polish.py"), "w").write("\n".join(out) + "\n")
