# 2026-11 기말대비 글용 추가 카드 1장 (실제 시험대비 자료 첫 페이지)
import sys
src = open(sys.argv[0].replace("make_card_2026-11-extra.py", "make_cards_2026-12.py")).read().split("POSTS = {")[0]
sys.argv = [sys.argv[0], sys.argv[1], "", sys.argv[2]]
exec(src)
im, d = base(7)
d.rectangle([W-200, 20, W, 90], fill=BG)  # 11월 카드엔 쪽번호 없음
exam(im, d, "실제 시험대비 자료", "에프엠 자체 제작 · 첫 페이지만 살짝 ^^",
     [("e_ox.png", "내용·어법 OX 점검"), ("d_blank.png", "논리구조 빈칸 시험"), ("a_ybm.png", "초고난도 변형 80문항")],
     "OX는 중간 점검일 뿐, 끝이 아니에요")
im.save("output/blog/2026-11/07-실제-시험대비-자료.png")
print("ok")
