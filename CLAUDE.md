# Couple: 커플 일상 애니메이션 숏츠 제작 저장소

- 목표: 커플 일상을 짧게 그린 9:16 애니메이션을 릴스 / 유튜브 숏츠 / 틱톡에 게시.
- 사용자가 영상 링크를 붙여넣으면 `analyze-short` 스킬, 트렌드 요청은 `trend-report` 스킬을 따른다.
- 결과물은 한국어로 작성한다.

## 구조
- `tools/fetch_ref.py`: 링크 → 메타/자막/썸네일, 영상 파일 → 컷 감지(cuts.json) + 2fps 컨택트시트.
- `references/<date>_<id>/analysis.md`: 레퍼런스별 분석. 목록은 `references/INDEX.md`.
- `style/STYLE_GUIDE.md`: 누적 스타일 가이드 (✅ 확정, 🧪 실험).
- `trends/YYYY-MM.md`: 월별 트렌드 리포트. `ideas/BACKLOG.md`: 소재 후보.
- `automation/PLAN.md`: 제작 자동화 검토 (단계별 도구·비용, 화·금 예약안).
- `characters/CHARACTER_BIBLE.md`: 우리 캐릭터 (귀여운 3D 아기 용 커플, 파이리 등 기존 캐릭터와 겹치지 않게). 생성 프롬프트 기준.

## 환경 제약
- 클라우드에서 YouTube 영상 스트림은 403 (봇 확인). 메타·자막·썸네일만 받아진다.
- 인스타 릴스는 yt-dlp 다운로드가 된다. `fetch_ref.py <릴스 URL>` 한 번으로 메타 + 컷 + 시트.
- 비주얼 분석 기본: `.claude/skills/watch` (claude-video) Gemini 엔진, gemini-flash-latest, `--start 0 --end 60`. 결과는 `gemini.md`.
- 프록시가 5분 넘는 요청을 끊는다. Gemini 503 과부하가 잦아 순차 실행 + 재시도.
- 대안: 사용자 업로드 mp4, Higgsfield `video_analysis_create` (크레딧 차감, 매번 동의 필요).
- `.claude/skills/youtube-digest` 는 자막 전용. 자막 없는 애니 숏츠에는 효과 적음.
- Agent Reach 1.6.1 (`~/.local/bin/agent-reach`, 스킬 `agent-reach`): Reddit·웹·X 검색 요약용. 환경 setup script 가 세션마다 설치. YouTube 는 여기서도 봇 차단, 인스타·X 상세는 로그인 필요.
- yt-dlp 는 `pip install -r requirements.txt`, JS 런타임은 node 사용.
- token-optimizer 플러그인은 `.claude/settings.json` enabledPlugins 로 이 저장소에서 꺼 둠 (계정 동기화 플러그인).
- 영상 원본(mp4 등)은 .gitignore, 분석 텍스트와 시트 이미지는 커밋.
- 기존 작품 캐릭터·그림체 복제 금지. 연출 공식과 소재 패턴만 추출.
