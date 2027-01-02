# 웹툰 콘티 만들기: python3 build.py  →  ../epXX-storyboard.md 전부 다시 만듦
# 인물 생김새·그림체 문장은 여기 한 곳만 고치면 모든 화에 반영된다.
import importlib.util, glob, os, re

CH = {
 "T": ("강태준", "Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, "
       "sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers)", "02_taejun.png"),
 "J": ("서지은", "Seo Jieun (18-year-old Korean girl, 170cm, very long wavy dark-brown hair with wispy bangs, elegant cat-like upturned eyes, "
       "pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks)", "06_jieun_front.png"),
 "D": ("류건", "Ryu Geon (18-year-old Korean boy, tall athletic build, jet-black hair fully slicked back showing the whole forehead, tanned skin, thick straight eyebrows, sharp narrow intimidating eyes, defined jaw, a small faint scar through the left eyebrow, tough unsmiling look that seems scary at first glance but a young boyish face with smooth skin, clearly a teenage student, NOT a grown man, NOT middle-aged, no wrinkles, "
       "dark brown eyes, navy school blazer, white shirt, dark tie)", "04_daejun.png"),
 "Y": ("최예린", "Choi Yerin (18-year-old Korean girl, long straight dark-brown hair parted to one side, small silver hoop earrings, sharp eyes, "
       "confident playful smile, navy school blazer, burgundy ribbon tie)", "05_yerin.png"),
 "S": ("윤서준", "Yoon Seojun (18-year-old Korean boy, fluffy messy brown hair with soft bangs, bright friendly eye-smile, navy school blazer, white shirt, dark tie)", "03_seojun.png"),
 "H": ("한소희", "Han Sohee (18-year-old Korean girl, short chin-length bob with see-through bangs, big round doe eyes, bright pink lip tint, "
       "cute but calculating smile, navy school blazer over a pastel pink cardigan, burgundy ribbon tie)", "07_sohee.png"),
 "U": ("이유나", "Lee Yuna (18-year-old Korean girl, long wavy light ash-blonde dyed hair, bright laughing eyes, big expressive smile, "
       "navy school blazer worn open, loosened burgundy ribbon tie, small earrings)", None),
 "R": ("박하은", "Park Haeun (20-year-old Korean college freshman, short wavy light-brown hair, round glasses, freckles, cheerful round face, oversized pastel hoodie, casual clothes)", None),
 "E": ("제이든 하", "Jayden Ha (21-year-old Korean-American college student, 185cm, strikingly handsome, slightly long wavy dark-brown hair, warm amber-brown eyes, gentle easy smile with a dimple, small silver ear cuff, casual clothes: denim jacket or soft plain sweater)", None),
 "O": ("오다은", "Oh Daeun (20-year-old Korean college freshman, high ponytail with wispy curled bangs, round bright puppy-like eyes, rosy cheeks, petite, sporty pastel zip-up jacket and jeans)", None),
 "M": ("지은 엄마", "Jieun's mother (Korean woman in her late 40s, shoulder-length dark hair, kind but tired eyes, cardigan)", None),
 "F": ("태준 아빠", "Taejun's father (Korean man in his late 40s, black hair with gray streaks, handsome but worn-out face, loose shirt)", None),
}
LOCK = ("Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, "
        "hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone.")
STYLE = ("Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, "
         "soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, "
         "single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.")

HOW = """## 쓰는 법 (힉스필드 웹사이트 Mangaka)

1. 컷마다 적힌 **참조 그림**(`output/webtoon/ref/` 안 파일)을 같이 올린다. 얼굴 고정의 핵심.
2. 각 컷의 `프롬프트`를 그대로 복사해 붙여 넣는다. 인물 생김새와 그림체 문장은 이미 들어 있다.
3. 대사는 그림에 넣지 않는다(한글이 깨짐). 그림이 다 나오면 대사·말풍선은 따로 넣는다.
4. 비율은 세로(9:16). 얼굴이 바뀐 컷은 같은 프롬프트로 다시 뽑는다.
"""


# 인물마다 늘 풍기는 분위기(아우라). 인물 문장 끝에 붙는다.
AURA = {
 "T": "aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes",
 "J": "aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes",
 "D": "aura of a tough-looking guy who is secretly gentle and devoted, steady grounded posture, rare small smile only for Jieun",
 "Y": "aura of fierce loyal energy, bold expressive gestures",
 "S": "aura of dry observant calm, the friend who sees through everything",
 "H": "aura of sweet doll-like charm hiding sharp possessive jealousy",
 "U": "aura of sunny chaotic mood-maker energy, honest and warm underneath",
 "R": "aura of bubbly talkative warmth",
 "E": "aura of sunny calm warmth hiding an old private grief, attentive patient eyes",
 "O": "aura of bright earnest puppy-like energy, eager to please",
 "M": "aura of warm motherly tiredness",
 "F": "aura of a broken, lonely, regretful father",
}
SHORT_HAIR_FROM = 36
# 2부(101화~): 대학생. 교복 대신 사복. 얼굴·머리는 그대로.
COLLEGE_FROM = 101
BUZZ_FROM, BUZZ_TO = 137, 172  # 136화 머리 깎음 ~ 171화(전역 직후)
GROW_FROM, GROW_TO = 172, 201  # 전역 뒤 9개월: 짧게 자란 머리
COLLEGE = {
 "T": "Kang Taejun (20-year-old Korean college freshman, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, "
      "sharp half-lidded dark eyes, pale skin, lazy charming smile, casual clothes NOT school uniform: black wool coat or dark jacket over a gray hoodie or plain knit, dark jeans)",
 "J": "Seo Jieun (20-year-old Korean college freshman, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair short, NOT long), elegant cat-like upturned eyes, "
      "pale skin, soft pink lips, casual clothes NOT school uniform: cream knit sweater, long camel coat or light cardigan depending on season, simple skirt or jeans, small tote bag)",
 "Y": "Choi Yerin (20-year-old Korean college student, long straight dark-brown hair parted to one side, small silver hoop earrings, sharp eyes, "
      "confident playful smile, casual clothes NOT school uniform: leather jacket over a white tee)",
 "S": "Yoon Seojun (20-year-old Korean college student, fluffy messy brown hair with soft bangs, bright friendly eye-smile, casual clothes NOT school uniform: oversized sweatshirt)",
 "U": "Lee Yuna (20-year-old Korean college student, long wavy light ash-blonde dyed hair, bright laughing eyes, big expressive smile, "
      "casual clothes NOT school uniform: colorful cardigan, small earrings)",
 "D": "Ryu Geon (20-year-old Korean college student, tall athletic build, jet-black hair fully slicked back showing the whole forehead, tanned skin, thick straight eyebrows, sharp narrow intimidating eyes, defined jaw, a small faint scar through the left eyebrow, tough unsmiling look that seems scary at first glance but a young boyish face with smooth skin, clearly a teenage student, NOT a grown man, NOT middle-aged, no wrinkles, "
      "warm brown eyes, casual clothes NOT school uniform: navy coat)",
}
# 3부(201화~): 스물여섯, 직장인. 얼굴·머리는 그대로, 옷과 분위기만 어른.
WORK_FROM = 201
WORK = {
 "T": "Kang Taejun (26-year-old Korean man who runs his father's small metal factory, 186cm, lean and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, "
      "sharp tired half-lidded dark eyes, faint stubble, pale skin, rarely smiles, work clothes NOT school uniform: navy work jacket with a small factory name patch over a gray tee, dark work pants, or a plain black suit for meetings)",
 "J": "Seo Jieun (26-year-old Korean advertising agency assistant manager, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair short, NOT long), elegant cat-like upturned eyes, "
      "pale skin, soft pink lips, cool composed face, office clothes NOT school uniform: tailored ivory blouse, slim slacks or pencil skirt, long camel coat, employee ID badge on a lanyard)",
 "Y": "Choi Yerin (26-year-old Korean woman, long straight dark-brown hair parted to one side, small silver hoop earrings, sharp eyes, confident playful smile, smart casual clothes NOT school uniform)",
 "S": "Yoon Seojun (26-year-old Korean man, fluffy messy brown hair with soft bangs, bright friendly eye-smile, office casual clothes NOT school uniform: cardigan over a shirt)",
 "U": "Lee Yuna (26-year-old Korean woman, long wavy light ash-blonde dyed hair, bright laughing eyes, big expressive smile, colorful stylish clothes NOT school uniform)",
 "R": "Park Haeun (26-year-old Korean graphic designer at an ad agency, short wavy light-brown hair, round glasses, freckles, cheerful round face, oversized pastel cardigan, employee ID badge)",
 "E": "Jayden Ha (29-year-old Korean-American man, 185cm, strikingly handsome, slightly long wavy dark-brown hair, warm amber-brown eyes, gentle easy smile with a dimple, small silver ear cuff, smart casual clothes: soft knit and long coat)",
 "O": "Oh Daeun (23-year-old Korean woman, ad agency intern, high ponytail with wispy curled bangs, round bright puppy-like eyes, rosy cheeks, petite, neat office clothes and an intern ID badge)",
 "F": "Taejun's father (Korean man in his mid 50s, mostly gray hair, thinner since a factory fire, worn-out kind face, a slight cough, old cardigan or work vest)",
 "M": "Jieun's mother (Korean woman in her early 50s, shoulder-length dark hair with a little gray, kind but tired eyes, cardigan)",
}
SHORT = {"T": "Taejun", "J": "Jieun", "D": "Geon", "Y": "Yerin", "S": "Seojun", "H": "Sohee", "U": "Yuna", "R": "Haeun", "E": "Jayden", "O": "Daeun", "M": "Jieun's mother", "F": "Taejun's father"}
try:
    import polish
except ImportError:
    polish = None
MOOD_RX = re.compile(r"light|lighting|glow|sunlight|sunset|sunrise|dusk|dawn|moonlight|lamp|fluorescent|firelight|neon|rain|mist|fog|snow|sepia|"
                     r"golden hour|morning light|night sky|streetlight", re.I)


def short(txt):
    for k, v in SHORT.items():
        txt = txt.replace("{" + k + "}", v)
    return txt


def render(mod, num):
    fmt = {k: (v[1][:-1] + ", " + AURA[k] + ")" if k in AURA and v[1].endswith(")") else v[1]) for k, v in CH.items()}
    lock = LOCK
    if int(num) >= SHORT_HAIR_FROM:  # 35화 끝에서 지은이 머리를 자름
        fmt["J"] = fmt["J"].replace("very long wavy dark-brown hair with wispy bangs", "sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long)")
        lock = LOCK + " Exception: Jieun's hair is now cut to shoulder length, unlike the reference."
    if int(num) >= COLLEGE_FROM:  # 2부: 대학생
        for k, v in COLLEGE.items():
            fmt[k] = v[:-1] + ", " + AURA[k] + ")"
        lock = LOCK.replace("Keep their school uniform unless the scene describes other clothes.",
                            "Everyone is now a college student in casual clothes, NOT school uniform; they look about two years older but have the same faces.") + \
               " Exception: Jieun's hair is shoulder length, unlike the reference."
    if int(num) >= WORK_FROM:  # 3부: 직장인
        for k, v in WORK.items():
            fmt[k] = v[:-1] + ", " + AURA[k] + ")"
        lock = LOCK.replace("Keep their school uniform unless the scene describes other clothes.",
                            "Everyone is now an adult in their mid-twenties in office or work clothes, NOT school uniform; they look about nine years older but have the same faces.") + \
               " Exception: Jieun's hair is shoulder length, unlike the reference."
    if BUZZ_FROM <= int(num) < BUZZ_TO:  # 입대~복학 직후: 태준 머리 짧음
        fmt["T"] = fmt["T"].replace("tousled jet-black hair with messy bangs just brushing his eyebrows", "very short military buzz-cut black hair (NOT long bangs)")
        lock = lock + " Exception: Taejun's hair is now a very short military buzz cut, unlike the reference."
    if GROW_FROM <= int(num) < GROW_TO or getattr(mod, "FLASH_GROW", False):  # FLASH_GROW: 3부 속 3년 전 회상 화
        fmt["T"] = fmt["T"].replace("tousled jet-black hair with messy bangs just brushing his eyebrows", "short tousled jet-black hair with short bangs above the eyebrows (shorter than in the reference, grown out after the army)")
        lock = lock + " Exception: Taejun's hair is now short with short bangs, shorter than in the reference."
    moods = (polish.MOOD.get(num, []) if polish else [])
    exprs = (polish.EXPR.get(num, {}) if polish else {})
    seq_i = -1
    used = set()
    for c in mod.CUTS:
        if isinstance(c[0], int):
            used |= {k for k in CH if "{" + k + "}" in c[4]}
    L = [f"# 《네가 나를 사랑하는 동안》 {mod.TITLE} — 콘티 ({sum(isinstance(c[0], int) for c in mod.CUTS)}컷)\n",
         f"장르: {'현대 오피스 로맨스' if int(num) >= WORK_FROM else '현대 캠퍼스 로맨스' if int(num) >= COLLEGE_FROM else '현대 학원 로맨스'} · 후회물 · 소꿉친구. 이번 화 핵심: **{mod.CORE}** 엔딩은 다음 화 떡밥.\n"]
    if getattr(mod, "HOLD", False):
        L.append("> 보류용: 1~4화 반응을 보고 올린다.\n")
    L.append(HOW)
    L.append("## 이번 화 등장인물 고정 문장\n")
    for k in CH:
        if k in used:
            desc_k = WORK.get(k, COLLEGE.get(k, CH[k][1])) if int(num) >= WORK_FROM else COLLEGE.get(k, CH[k][1]) if int(num) >= COLLEGE_FROM else CH[k][1]
            L.append(f"- **{CH[k][0]}**: `{desc_k}`")
    L.append(f"- **그림체(모든 컷 끝에 붙음)**: `{STYLE}`\n")
    for c in mod.CUTS:
        if c[0] == "SEQ":
            seq_i += 1
            L.append(f"\n## {c[1]}\n"); continue
        if c[0] == "TITLE":
            L.append(f"> {c[1]}\n"); continue
        n, size, desc, line, prompt = c
        if not prompt:  # 휴대폰 화면 컷
            L.append(f"### 컷 {n} · {size}")
            L.append(f"- 장면: {desc}")
            for ln in filter(None, line.split("\n")):
                L.append(f"- 대사: {ln}")
            L.append("- 휴대폰 화면 컷: 그림 AI 안 씀(phone_panels.py로 직접 그림, 크레딧 0)\n")
            continue
        L.append(f"### 컷 {n} · {size}")
        L.append(f"- 장면: {desc}")
        for ln in filter(None, line.split("\n")):
            L.append(f"- 대사: {ln}")
        refs = [CH[k][2] for k in CH if "{" + k + "}" in prompt + getattr(mod, "EXTRA", {}).get(n, "") and CH[k][2]]
        if refs:
            L.append("- 참조 그림: " + ", ".join(refs))
        head = lock + " " if refs else ""
        extra = getattr(mod, "EXTRA", {}).get(n, "") + short(exprs.get(n, ""))
        if 0 <= seq_i < len(moods) and not MOOD_RX.search(prompt):
            extra += f" Mood: {moods[seq_i]}."
        L.append(f"- 프롬프트:\n```\n{head}{prompt.format(**fmt)}{extra} {STYLE}\n```\n")
    L.append("\n## 다음 화 떡밥\n")
    L += [f"- {x}" for x in mod.NEXT]
    return "\n".join(L) + "\n"


here = os.path.dirname(os.path.abspath(__file__))
for p in sorted(glob.glob(os.path.join(here, "ep*.py"))):
    num = os.path.basename(p)[2:-3]
    spec = importlib.util.spec_from_file_location("ep", p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    nums = [c[0] for c in mod.CUTS if isinstance(c[0], int)]
    assert nums == list(range(1, len(nums) + 1)), f"{p}: 컷 번호가 어긋남"
    out = os.path.join(here, "..", f"ep{num}-storyboard.md")
    open(out, "w").write(render(mod, num))
    print(out, len(nums), "컷")
