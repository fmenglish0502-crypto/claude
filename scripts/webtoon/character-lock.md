# 캐릭터 얼굴 고정하기 (힉스필드 Mangaka)

참조 그림은 `output/webtoon/ref/`에 있다. 사용자가 만든 캐릭터 시트를 인물별로 잘라 둔 것이다.

| 파일 | 인물 |
|---|---|
| `00_full_sheet.png` | 원본 시트 전체 |
| `01_jieun.png` | 서지은 |
| `02_taejun.png` | 강태준 |
| `03_seojun.png` | 윤서준 |
| `04_daejun.png` | 강대준 |
| `05_yerin.png` | 최예린 |

> 주의: 서준과 대준이 거의 같은 얼굴로 나왔다. 대준만 아래 360도 시트를 다시 뽑을 때
> 문장 끝에 `short neatly side-parted hair, slightly tanned skin, more mature calm face`를 붙여 구별되게 만든다.

## 1단계 — 인물마다 360도 시트 한 장씩 만들기

그 인물의 참조 그림 1장을 올리고 아래를 붙여 넣는다. 원래 프롬프트는 "애니메이션 그림체로 바꾸기"였는데,
지금 그림체(고급 웹툰풍)를 그대로 지키도록 고쳤다.

```
Use the uploaded character image as the strict identity anchor.
Re-draw the SAME character in exactly the same premium Korean manhwa style as the reference.
Do NOT change the face identity, facial structure, gender, age impression, hairstyle, eye shape, skin tone or school uniform.

Create a full 360-degree head-and-shoulders turnaround sheet with 8 views:
- 0° front view
- 30° quarter-left
- 60° half-left
- 90° left profile
- 150° back-left
- 180° back view
- 210° back-right
- 270° right profile

Style:
- Glossy semi-realistic Korean webtoon rendering, fine detailed hair strands
- Soft muted lavender-gray palette, subtle rim light, clean refined linework
- Consistent head proportions in every angle
- Neutral calm expression in every view

Layout:
- All 8 angles on a single model sheet, even framing, fixed character scale
- White or very light gray background
- 9:16 vertical sheet
- No text, no labels

Goal: a professional turnaround sheet for consistent character generation in every future webtoon panel.
```

## 2단계 — 모든 컷 앞에 붙는 고정 문장

콘티(`ep0X-storyboard.md`)의 프롬프트 맨 앞에 이미 들어가 있다. 컷마다 적힌 **참조 그림**을 같이 올린다.
1단계에서 만든 360도 시트가 있으면 그것도 같이 올리면 더 잘 고정된다.

```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape, skin tone, age impression and school uniform with no changes. Do not redesign anyone.
```

## 얼굴이 그래도 바뀌면

- 두 사람이 나오는 컷은 두 사람의 참조 그림을 **둘 다** 올린다.
- 한 컷에 세 명 이상은 잘 무너진다. 두 명까지로 나눠 그린다.
- 같은 프롬프트로 2~3번 뽑아서 제일 닮은 것을 고른다.
