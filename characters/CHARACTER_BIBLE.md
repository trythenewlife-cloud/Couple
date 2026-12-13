# 캐릭터 바이블: Mochi Dragons (모찌 & 피치)

결정일: 2026-12-01. 그림체는 귀여운 3D (봉제인형 질감, 실사형 아님).
이름·색 확정: 2026-12-13. ChatGPT 로 만든 기준 이미지를 기준으로 한다 (파일은 `characters/sheets/` 에 커밋 예정).
사용자 요청: "파이리 닮은 귀여운 용". 포켓몬 캐릭터와 겹치지 않는 오리지널 아기 용으로 설계한다.

## 파이리와 겹치지 않게 하는 규칙
| 파이리 특징 | 우리 캐릭터 |
|---|---|
| 주황·빨강 몸 | 차분한 세이지 초록(남친), 살구빛 피치 핑크(여친) |
| 꼬리 끝에 항상 불꽃 | 꼬리에 불 없음. 불은 감정이 터질 때 입·코로만 나온다 |
| 날개·뿔 없음 | 작은 박쥐형 날개 + 둥근 뿔 2개 |
| 도마뱀형 길쭉한 체형 | 찹쌀떡처럼 둥근 2.5등신, 짧은 팔다리 |
| 크림색 배 | 배에 비늘 줄무늬 없음, 몸통 단색 + 볼터치 |

## 남친: 모찌 Mochi
- 크기: 여친보다 1.3배 크고 통통하다.
- 색: 차분한 세이지 초록 몸 (기준 이미지 측정 약 #a1a67a, 그늘 쪽 #69916c). 처음 계획한 파스텔 민트보다 채도가 낮다. 뿔·등 지느러미 3개는 몸보다 진한 초록, 크림색 날개 막.
- 고정 의상: 베이지 쪽 크림 후드티 (약 #d9bd9c), 가슴에 "Mochi Dragons". 하의 없음 (상의만).
- 성격: 계획형, 진지함, 늘 지는 쪽. 엔딩에 무표정으로 카메라를 응시하는 담당.

## 여친: 피치 Peachy
- 크기: 작고 동글동글하다.
- 색: 살구빛 피치 핑크 몸 (기준 이미지 측정 약 #eeab9f), 분홍 리본 1개 (머리 뿔 사이), 하트 모양 꼬리 끝.
- 고정 의상: 노란 카디건.
- 성격: 즉흥형, 먹는 거 좋아함, 결국 원하는 걸 얻는 쪽.

## 용이라서 가능한 개그 장치
- 감정 = 불과 연기: 당황하면 콧김 연기, 화나면 작은 불꽃, 부끄러우면 귀에서 김.
  (햄스터 영상의 털 상태처럼 대사 없이 감정을 보여주는 장치)
- 불로 생활하기: 라면 끓이기, 겨울 손난로, 실수로 케이크 촛불 대신 케이크를 태움.
- 날개: 작아서 거의 못 난다. 계단 대신 날려다 실패하는 개그.

## 연출 기본값 (STYLE_GUIDE 기준)
- 15~20초, 대사 없음, 3~5샷, 상단 문구 한 줄 (한/영).
- 엔딩: 남친 무표정 응시 또는 루프.
- 소리: 생활 소리 + 불·연기 효과음, 필요하면 짧은 감탄사.

## AI 생성용 기본 프롬프트 (영문, 매 편 동일하게 유지)
```
Two original baby dragon characters, cute stylized 3D, soft plush felt texture,
big glossy eyes, rosy cheeks, round mochi-shaped bodies, 2.5-head proportion,
short arms and legs, tiny bat-like wings, two small rounded horns, no flame on tail.
Boyfriend (Mochi): larger, muted sage green body, darker green horns and three soft back fins,
beige-cream hoodie with "Mochi Dragons". Girlfriend (Peachy): smaller, apricot peach pink body, one pink ribbon between horns,
heart-shaped tail tip, yellow cardigan. Warm cozy lighting, 9:16 vertical.
```
- 금지어: Charmander, Pokemon, orange lizard, flame tail.
- 기준 이미지를 첨부할 수 있으면 색 이름 대신 "keep the exact colors of the attached image" 를 쓴다. 색 이름(sage green 등)은 첨부가 없을 때만 쓴다.

## 미정
- 캐릭터 시트 3장 (남친, 여친, 크기 비교). 사용자가 ChatGPT 에서 기준 이미지로 생성 예정.
- 기준 이미지와 시트 파일을 `characters/sheets/` 에 커밋.
- 인스타·유튜브·틱톡 핸들 중복 확인.
