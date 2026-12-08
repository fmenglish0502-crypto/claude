# 사람이 나오는 컷마다 네 가지가 다 있는지 점검: 각도 / 표정 / 행동 / 분위기(빛·날씨)
#   python3 prompt_check.py 06 07 ...  (아무것도 안 주면 6화부터 전부)
import re, sys, glob, os, importlib.util
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = {
 "각도": r"seen from the side|front view|frontal|facing the camera|symmetrical|turned to the (LEFT|RIGHT)|facing (LEFT|RIGHT)|profile|side view|split framing|"
         r"high angle|from above|overhead|low angle|from below|from behind|back view|over-the-shoulder|over (his|her|the) shoulder|wide shot|wide lonely shot",
 "표정": r"smil|grin|smirk|laugh|tear|cry|crying|sob|frown|glare|glaring|shock|surpris|blush|flush|calm|blank|expressionless|nervous|hesitat|sad|"
         r"eyes (wide|widen|glisten|trembl|red|wet|shut|closed|half|soft|cold|dark|narrow)|widening|pale|angry|anger|furious|guilt|relie|panic|fear|"
         r"worried|wary|shy|embarrass|irritat|annoy|sulky|pout|hollow|empty|stiff|tense|teasing|playful|sincere|tender|determined|resign|bitter|"
         r"disbelief|desperate|hopeful|hope|lost|confus|uneasy|concern|serious|cold|warm|gentle|soft|proud|satisf|triumph|disgust|torn|ashamed|shame|"
         r"harden|wound|merciless|deadpan|flat|shatter|unwavering|wet|rigid|controlled|accus|outrag|numb|defian|longing|startl|uneasy|earnest|stern|urgent|effort|flicker|crushed|distant|conflict|knit|awkward|remorse|irritat|evasive|coward|lonely|longing|patient|focused|excited|cheer|eager|careless|distracted|oblivious|dazed|wince|pain|exhaust|tired|startl|thoughtful|stubborn|defensive|suspicious|sly|innocent|protective|resol|grim|sorrow|miserable|knowing|quiet|frustrat|indifferen|guarded|relaxed|confident|bored|restless|"
         r"breath|biting her lip|lips? (parted|tremble|pressed)|jaw (tight|clench)|frozen|freez",
 "행동": r"tap|fold|fry|clap|curl|haul|swap|drag|fight|routine|sleep|asleep|wait|search|discover|collect|swept|limp|hurry|nap|holding|hold|lean|walk|run|reach|ruffl|grip|hands? in (his|her) pockets|stand|sit|kneel|crouch|lying|lie |hug|wrap|press|pull|push|"
         r"turn|look|glanc|stare|watch|wav|point|nod|shak|bow|lift|drop|throw|tear|open|clos|type|typing|wip|bend|climb|carry|carrying|"
         r"cover|rub|touch|grab|clasp|hook|cling|tug|slid|step|stop|rest|resting|peek|search|read|sing|strum|play|eat|tossing|kiss|hiding|"
         r"pacing|answering|speaking|calling|whisper|shout|laugh|apolog|offer|hand(ing)?|put|place|placing|adjust|check|swip|scroll|unlock",
 "분위기": r"golden|summer heat|hot july|dim|dark|bright|pale|harsh|hush|silence|silent|quiet|tension|tense|chaos|noisy|air|sepia|memory|light|glow|sun|sunset|dusk|dawn|morning|night|evening|rain|mist|fog|snow|shadow|lamp|moon|fluorescent|neon|bokeh|"
           r"atmosphere|mood|cinematic|dramatic|warm|cold blue|gray|grey|sky|sea|wind|spring|summer|petal|cherry|firelight|fire|sparks",
}
PEOPLE = re.compile(r"\{[TJDYSHMFUREO]\}")

def load(ep):
    s = importlib.util.spec_from_file_location("e", os.path.join(HERE, f"ep{ep}.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m

def check(ep):
    import polish
    m = load(ep); extra = getattr(m, "EXTRA", {}); miss = defaultdict(list)
    moods = polish.MOOD.get(ep, []); exprs = polish.EXPR.get(ep, {}); seq_i = -1
    for c in m.CUTS:
        if c[0] == "SEQ":
            seq_i += 1
        if not isinstance(c[0], int) or not c[4]:
            continue
        txt = c[4] + extra.get(c[0], "") + exprs.get(c[0], "") + (" " + moods[seq_i] if 0 <= seq_i < len(moods) else "")
        if not PEOPLE.search(txt) or re.search(r"no faces?\b|no people|no full face|no eyes visible", txt, re.I):
            continue
        for k, rx in RULES.items():
            if not re.search(rx, txt, re.I):
                miss[k].append(c[0])
    return miss

if __name__ == "__main__":
    eps = sys.argv[1:] or sorted(os.path.basename(p)[2:-3] for p in glob.glob(os.path.join(HERE, "ep[0-9]*.py")) if int(os.path.basename(p)[2:-3]) >= 6)
    total = 0
    for e in eps:
        miss = check(e); n = sum(len(v) for v in miss.values()); total += n
        if n:
            print(e, dict(miss))
    print("빠진 항목 합계:", total)
