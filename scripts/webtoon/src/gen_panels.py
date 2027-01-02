# 콘티의 컷을 힉스필드 GPT 이미지로 그린다.
#   python3 gen_panels.py 01            → 1화 전체 (이미 있는 컷은 건너뜀)
#   python3 gen_panels.py 01 3 14       → 1화 3, 14컷만 다시 (있어도 새로 그림)
# 결과: output/webtoon/hf/ep01/NN.png
import re, sys, os, subprocess, concurrent.futures as cf, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
# output/webtoon/ref 그림 → 힉스필드 업로드 ID (컨테이너가 바뀌어도 그대로 쓸 수 있음)
UPLOAD = {
    "02_taejun.png": "bf7dd771-bcf5-4401-b502-3b51bcaaf089",
    "01_jieun.png": "b7491231-bdde-4d7a-b631-280dbad89e93",
    "03_seojun.png": "603190f6-ba5b-42d5-b11d-63f79684ffb0",
    "04_daejun.png": "0ef9e249-8960-43a4-a45b-c1cfa04ace4a",  # 1-2 무섭게 생긴 순정파 시트
    "07_sohee.png": "a9e6c4ee-a8f9-439b-b54d-b4fc0079fab9",
    "05_yerin.png": "e8db370c-3254-4640-983c-8be5fec06187",
    "06_jieun_front.png": "947e8556-1207-4765-bf3f-eec67e0b34cb",
}
MODEL = "gpt_image_2_6"
QUALITY = os.environ.get("HF_QUALITY", "low")  # 크레딧 아끼기: low 0.75 / medium 1


def cuts(ep):
    s = open(os.path.join(ROOT, "scripts/webtoon", f"ep{ep}-storyboard.md")).read()
    for blk in re.split(r"\n### 컷 ", s)[1:]:
        n = int(blk.split(" ", 1)[0])
        refs = re.search(r"- 참조 그림: (.*)", blk)
        refs = [r.strip() for r in refs.group(1).split(",")] if refs else []
        prompt = re.search(r"```\n(.*?)\n```", blk, re.S).group(1)
        yield n, refs, prompt


def draw(ep, n, refs, prompt, out):
    cmd = ["higgsfield", "generate", "create", MODEL, "--prompt", prompt, "--quality", QUALITY,
           "--aspect_ratio", "9:16", "--wait"]
    for r in refs:
        if r not in UPLOAD:
            return f"컷 {n}: 업로드 ID 없음 {r}"
        cmd += ["--image", UPLOAD[r]]
    for attempt in range(2):
        p = subprocess.run(cmd, capture_output=True, text=True)
        urls = re.findall(r"https://\S+\.(?:png|jpg|jpeg|webp)", p.stdout)
        if p.returncode == 0 and urls:
            urllib.request.urlretrieve(urls[-1], out)
            return f"컷 {n}: 완료"
    return f"컷 {n}: 실패 — {(p.stdout + p.stderr).strip()[-200:]}"


if __name__ == "__main__":
    ep = sys.argv[1]
    only = {int(x) for x in sys.argv[2:]}
    d = os.path.join(ROOT, "output/webtoon/hf", f"ep{ep}")
    os.makedirs(d, exist_ok=True)
    jobs = []
    from phone_panels import phone_cuts
    skip = set(phone_cuts(ep))  # 휴대폰 화면 컷은 phone_panels.py가 그림
    import importlib.util as iu
    sp = iu.spec_from_file_location("e", os.path.join(os.path.dirname(os.path.abspath(__file__)), f"ep{ep}.py"))
    em = iu.module_from_spec(sp); sp.loader.exec_module(em)
    skip |= set(getattr(em, "NO_AI", set()))  # 다시 쓰거나 확대로 만드는 컷
    for n, refs, prompt in cuts(ep):
        if n in skip:
            continue
        out = os.path.join(d, f"{n:02d}.png")
        if only and n not in only:
            continue
        if not only and os.path.exists(out):
            continue
        jobs.append((n, refs, prompt, out))
    print(f"{len(jobs)}컷 그리기 시작", flush=True)
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda j: draw(ep, *j), jobs):
            print(r, flush=True)
