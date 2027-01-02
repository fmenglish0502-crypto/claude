# 《네가 나를 사랑하는 동안》 64화 — 「7시, 다시」 — 콘티 (25컷)

장르: 현대 학원 로맨스 · 후회물 · 소꿉친구. 이번 화 핵심: **태준이 "7시 편의점 앞"이라고 문자를 보낸다. 지은은 가족 외식 중이라 휴대폰이 꺼져 있다. 태준은 작년 지은처럼 9시까지 기다린다. 그제야 그날의 지은을 이해한다.** 엔딩은 다음 화 떡밥.

## 쓰는 법 (힉스필드 웹사이트 Mangaka)

1. 컷마다 적힌 **참조 그림**(`output/webtoon/ref/` 안 파일)을 같이 올린다. 얼굴 고정의 핵심.
2. 각 컷의 `프롬프트`를 그대로 복사해 붙여 넣는다. 인물 생김새와 그림체 문장은 이미 들어 있다.
3. 대사는 그림에 넣지 않는다(한글이 깨짐). 그림이 다 나오면 대사·말풍선은 따로 넣는다.
4. 비율은 세로(9:16). 얼굴이 바뀐 컷은 같은 프롬프트로 다시 뽑는다.

## 이번 화 등장인물 고정 문장

- **강태준**: `Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers)`
- **서지은**: `Seo Jieun (18-year-old Korean girl, 170cm, very long wavy dark-brown hair with wispy bangs, elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks)`
- **지은 엄마**: `Jieun's mother (Korean woman in her late 40s, shoulder-length dark hair, kind but tired eyes, cardigan)`
- **그림체(모든 컷 끝에 붙음)**: `Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.`


## ① 문자

### 컷 1 · 클로즈업
- 장면: 태준이 보낸 문자.
- 휴대폰 화면 컷: 그림 AI 안 씀(phone_panels.py로 직접 그림, 크레딧 0)

### 컷 2 · 중간
- 장면: 같은 시각. 지은네 거실. 엄마가 지은을 재촉한다.
- 대사: 지은 엄마: 지은아, 빨리! 할아버지 예약해 놓으셨어!
- 프롬프트:
```
Jieun's mother (Korean woman in her late 40s, shoulder-length dark hair, kind but tired eyes, cardigan, aura of warm motherly tiredness) in the living room putting on her coat and calling up the stairs with a cheerful hurried smile, warm afternoon light. Front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 3 · 중간
- 장면: 지은이 급히 내려오다 휴대폰을 충전기에서 뽑는다. 배터리 3%.
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) in casual clothes NOT school uniform rushing down the stairs, yanking her phone off a charger, phone screen glowing with a low battery, afternoon light. Side view. panicked hurried face, running. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 4 · 클로즈업
- 장면: 꺼지는 화면.
- 프롬프트:
```
Close-up of a phone screen going black in a girl's hand inside a moving car, warm golden light through the window. No face. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```


## ② 7시

### 컷 5 · 전체
- 장면: 저녁 7시. 편의점 앞. 태준이 서 있다. 손에 작은 케이크 상자.
- 대사: 자막: 오후 7시.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. 7 PM in front of a small convenience store, Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) in casual clothes NOT school uniform standing with a small cake box, neatly combed hair, glowing store sign, dusk sky. Full body, front view. nervous hopeful smile. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 6 · 클로즈업
- 장면: 태준이 휴대폰을 본다. 읽음 표시가 없다.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) checking his phone with a hopeful nervous smile, dusk light on his face. High angle, three-quarter view turned to the LEFT. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 7 · 중간
- 장면: 같은 시각. 한정식집. 가족과 웃는 지은.
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) at a traditional Korean restaurant table with Jieun's mother (Korean woman in her late 40s, shoulder-length dark hair, kind but tired eyes, cardigan, aura of warm motherly tiredness) and elderly grandparents, laughing as they bring out a birthday dessert, warm golden restaurant light. Wide shot. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```


## ③ 8시

### 컷 8 · 전체
- 장면: 8시. 편의점 앞 벤치. 태준이 앉아 있다.
- 대사: 자막: 오후 8시.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. 8 PM, Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) sitting alone on the bench outside the convenience store holding the cake box on his knees, dark sky, fluorescent store light. Wide lonely shot. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 9 · 클로즈업
- 장면: 태준이 전화를 건다. '전원이 꺼져 있어…'
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) holding the phone to his ear, his smile fading into worry, fluorescent light. Side profile facing RIGHT. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 10 · 클로즈업
- 장면: 태준.
- 대사: 태준(속마음): 안 오는 거겠지. 당연하지.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) lowering the phone with a bitter, resigned smile, eyes downcast, cold fluorescent light. Front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 11 · 중간
- 장면: 편의점 알바생이 창 너머로 태준을 흘끔 본다.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. A convenience store clerk glancing curiously through the glass at Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) sitting outside, bright store interior light. Over-the-shoulder shot from inside the store. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```


## ④ 9시

### 컷 12 · 전체
- 장면: 9시. 바람이 분다. 태준이 여전히 그 자리.
- 대사: 자막: 오후 9시.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. 9 PM, a cool spring wind blowing petals across the empty street, Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) still sitting on the bench hugging the cake box, streetlight. Wide shot, high angle. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 13 · 회상 (세피아)
- 장면: 작년 이 시각. 같은 벤치에 앉아 있던 지은.
- 프롬프트:
```
Sepia flashback of a girl with long hair sitting on the same bench at night, holding her phone, eyes wet, lonely streetlight. Wide lonely shot. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 14 · 클로즈업
- 장면: 태준이 눈을 감는다.
- 대사: 태준(속마음): 이런 기분이었구나. 두 시간이.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) closing his eyes as the realization hits, lips trembling, cold streetlight. Straight front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 15 · 클로즈업
- 장면: 태준.
- 대사: 태준(속마음): 기다리는 거, 이렇게 비참한 거였구나. 넌 이걸 11년이나 했고.
- 참조 그림: 02_taejun.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Kang Taejun (18-year-old Korean boy, 186cm, slim and tall, tousled jet-black hair with messy bangs just brushing his eyebrows, both eyes always clearly visible, youthful handsome boyish face, sharp half-lidded dark eyes, pale skin, lazy charming smile, navy school blazer with a gold emblem, white shirt, loosened navy striped tie, gray trousers, aura of effortless lazy charisma and dangerous charm, relaxed confident body language, teasing playful eyes) pressing his fist against his mouth, tears welling, streetlight. Three-quarter view turned to the LEFT. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 16 · 클로즈업
- 장면: 케이크 상자 위 '생일 축하해' 리본.
- 프롬프트:
```
Close-up of a small cake box with a ribbon and a tag reading happy birthday, resting on a boy's knees, cold light. No face. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```


## ⑤ 엔딩 — 65화 떡밥

### 컷 17 · 중간
- 장면: 10시. 지은네 차가 골목으로 들어온다.
- 프롬프트:
```
10 PM, a family car pulling into the dark residential alley, headlights sweeping across the gate, quiet night. Wide shot. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 18 · 클로즈업
- 장면: 지은이 방에서 충전기를 꽂는다. 화면이 켜진다.
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) plugging in her phone at her desk, the screen lighting up with notifications, her face lit blue, night. Front view. tired face. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 19 · 클로즈업
- 장면: 문자를 본 지은. 시간을 본다. 10시 12분.
- 대사: 지은: …7시?
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes)'s eyes widening in shock at the message, hand covering her mouth, blue phone glow. Straight front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 20 · 중간
- 장면: 지은이 창문을 연다. 건너편 창은 불이 꺼져 있다.
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) flinging open her window and looking across at the opposite window, which is dark, cold night air, streetlight. Seen from behind. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 21 · 클로즈업
- 장면: 지은이 휴대폰을 쥐고 망설인다.
- 대사: 지은(속마음): 기다렸어…? 진짜로?
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) clutching her phone to her chest, torn and trembling, moonlight. Side profile facing RIGHT. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 22 · 전체
- 장면: 다음 날 아침. 지은이 대문을 연다.
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Early next morning, Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) in her school uniform opening her front gate, soft pale morning light. Full body, front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 23 · 클로즈업
- 장면: 대문 손잡이에 걸린 케이크 상자.
- 프롬프트:
```
Close-up of a small cake box hanging by its ribbon from the iron gate handle, morning dew, soft light. No people. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 24 · 클로즈업
- 장면: 상자에 붙은 쪽지.
- 프롬프트:
```
Close-up of a folded note taped to the cake box in boyish handwriting, morning light. No people. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```

### 컷 25 · 클로즈업
- 장면: 지은이 쪽지를 읽는다.
- 대사: 쪽지: 작년엔 미안했어. 생일 축하해.
- 대사: 자막: 65화 — 「쪽지」
- 참조 그림: 06_jieun_front.png
- 프롬프트:
```
Use the attached character reference sheet(s) as the strict identity anchor. Keep each character's exact face, facial structure, hairstyle silhouette, eye shape and skin tone with no changes. Copy only their identity from the references, NOT the pose or head angle: follow the camera angle and pose written in the scene. Keep their school uniform unless the scene describes other clothes. Do not redesign anyone. Exception: Jieun's hair is now cut to shoulder length, unlike the reference. Close-up of Seo Jieun (18-year-old Korean girl, 170cm, sleek shoulder-length dark-brown bob with wispy bangs (hair cut short, NOT long), elegant cat-like upturned eyes, pale skin, soft pink lips, navy school blazer with a gold emblem, white shirt, burgundy ribbon tie, gray pleated skirt, black knee socks, aura of quiet elegance and proud cat-like poise, composed posture, emotions held behind her eyes) reading the note with trembling lips and wet eyes, morning light. Front view. Premium Korean vertical romance webtoon, glossy semi-realistic manhwa rendering, fine detailed hair strands, delicate refined linework, soft muted lavender-gray palette, cinematic lighting, 9:16 vertical panel, consistent character design, single full-frame illustration, one panel only, no comic panel grid, age-appropriate, modest school uniform with knee-length skirt, no suggestive poses or camera angles, no low angles under skirts, no text, no speech bubbles.
```


## 다음 화 떡밥

- 다음 날 아침, 지은 대문에 걸린 케이크 상자와 쪽지. "작년엔 미안했어. 생일 축하해."
- 65화 「쪽지」
