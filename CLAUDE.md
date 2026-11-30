# Couple: 커플 일상 애니메이션 숏츠 제작 저장소

- 목표: 커플 일상을 짧게 그린 9:16 애니메이션을 릴스 / 유튜브 숏츠 / 틱톡에 게시.
- 사용자가 영상 링크를 붙여넣으면 `analyze-short` 스킬, 트렌드 요청은 `trend-report` 스킬을 따른다.
- 결과물은 한국어로 작성한다.

## 구조
- `tools/fetch_ref.py`: 링크 → 메타/자막/썸네일, 영상 파일 → 컷 감지(cuts.json) + 2fps 컨택트시트.
- `references/<date>_<id>/analysis.md`: 레퍼런스별 분석. 목록은 `references/INDEX.md`.
- `style/STYLE_GUIDE.md`: 누적 스타일 가이드 (✅ 확정, 🧪 실험).
- `trends/YYYY-MM.md`: 월별 트렌드 리포트. `ideas/BACKLOG.md`: 소재 후보.

## 환경 제약
- 클라우드에서 YouTube 영상 스트림은 403 (봇 확인). 메타·자막·썸네일만 받아진다.
- 비주얼 분석: 사용자 업로드 mp4, 또는 Higgsfield `video_analysis_create` (크레딧 차감, 매번 동의 필요).
- yt-dlp 는 `pip install -r requirements.txt`, JS 런타임은 node 사용.
- token-optimizer 플러그인 훅이 .jpg Read 를 막는다. 컨택트시트를 보려면 훅 예외가 필요하다.
- 영상 원본(mp4 등)은 .gitignore, 분석 텍스트와 시트 이미지는 커밋.
- 기존 작품 캐릭터·그림체 복제 금지. 연출 공식과 소재 패턴만 추출.
