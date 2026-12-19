import json, sys, re, time, urllib.parse, subprocess, html
out = sys.argv[1]; queries = sys.argv[2:]
UA = "Mozilla/5.0 (Linux; Android 14)"
def get(url):
    r = subprocess.run(["curl","-s","-m","25","-A",UA,"-H","Referer: https://m.blog.naver.com/",url],capture_output=True)
    return r.stdout.decode("utf-8","ignore")
seen = {}
for q in queries:
    for page in (1,2):
        u = "https://m.blog.naver.com/api/search/post?keyword=%s&page=%d&sortType=SIM" % (urllib.parse.quote(q), page)
        try: lst = json.loads(get(u))["result"]["list"]
        except Exception as e: print("fail", q, e); continue
        for it in lst:
            k = (it["blogId"], it["logNo"])
            if k not in seen: seen[k] = re.sub("<[^>]+>","",it["title"])
        time.sleep(0.5)
print("posts", len(seen))
res = []
for (b, n), t in list(seen.items())[:60]:
    h = get("https://m.blog.naver.com/PostView.naver?blogId=%s&logNo=%s" % (b, n))
    m = re.findall(r'<p class="se-text-paragraph[^"]*"[^>]*>(.*?)</p>', h, re.S)
    txt = "\n".join(html.unescape(re.sub("<[^>]+>","",x)).strip() for x in m)
    txt = "\n".join(l for l in txt.split("\n") if l.strip())
    res.append({"id": f"{b}/{n}", "title": t, "text": txt[:6000]})
    time.sleep(0.4)
json.dump(res, open(out,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", len(res), sum(1 for r in res if len(r["text"])>200))
