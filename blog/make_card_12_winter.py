# 12월 풍경 글 아래에 붙일 겨울방학 특강 안내 카드 1장 (12-5)
# 사용: python3 blog/make_card_12_winter.py <폰트폴더> <출력폴더>
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "make_cards_2026-12.py")).read().split("POSTS = {")[0]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/nonexistent"]
exec(src)
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
im, d = base(5, 5)
info(d, "2026-27 겨울방학", "중1~중3", "문법특강",
     [("기간", "1월 11일 ~ 교재 끝날 때까지"), ("시간", "낮 12시 ~ 오후 2시"),
      ("수강료", "28만원"), ("고등부", "방학 중 오후 2시 ~ 4시로 변경")],
     "날짜가 아니라 '교재 완주'가 끝입니다")
im.save(f"{OUT}/12-5.png"); print("ok")
