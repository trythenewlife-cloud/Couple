---
name: analyze-short
description: 사용자가 YouTube/Shorts/TikTok/Reels 링크나 영상 파일을 붙여넣으면 레퍼런스로 분석하고 style/STYLE_GUIDE.md 를 갱신한다. "분석해줘", "이 스타일 배워", 링크만 붙여넣은 경우에도 사용.
---

# 레퍼런스 숏츠 분석

1. 수집: `python3 tools/fetch_ref.py "<URL>"` (필요시 `pip install -r requirements.txt`).
   - 결과 폴더 `references/<date>_<id>/` 에 meta.json, transcript.txt, thumbnail, analysis.md 생성.
   - 클라우드 환경에서는 YouTube 영상 다운로드가 403으로 막힌다. 메타/자막/썸네일만 받아진다.
2. 비주얼 확보 (택1, 위에서부터 우선):
   - 기본: `watch` 스킬 Gemini 엔진. 환경변수 GEMINI_API_KEY 사용.
     `WATCH_GEMINI_MODEL=gemini-flash-latest timeout 290 python3 .claude/skills/watch/scripts/watch.py "<URL>" --start 0 --end 60 --question "<분석 질문>" > references/<폴더>/gemini.md`
     - `--start/--end` 를 꼭 준다 (static 모드, 약 1분). 기본 agentic 모드는 5분을 넘겨 프록시가 끊는다.
     - 503(과부하)이면 20초 쉬고 gemini-3.5-flash-lite 로 재시도 (빠르지만 묘사가 덜 정확할 수 있음). gemini-2.5-flash 는 404. 여러 개는 순차 실행.
     - 질문은 TEMPLATE 항목(장면별 타임라인, 훅, 그림체, 색감, 자막, 음성, 컷 수, 엔딩, 공감)을 그대로 묻는다.
   - 인스타 릴스 링크: `python3 tools/fetch_ref.py "<릴스 URL>"` 가 영상을 내려받아 cuts.json + sheet_*.jpg 까지 만든다 (2026-11-30 확인).
     sheet 를 Read 로 직접 보고, 소리는 `watch.py references/<폴더>/video.mp4 --engine gemini --question "<소리 질문>"` 로 확인. 조회수는 제공 안 됨.
   - AI 생성 영상은 같은 배경 클립이 이어져 컷 감지가 적게 잡힌다. 시트로 샷 수를 직접 센다.
   - 사용자가 mp4를 올렸으면: `python3 tools/fetch_ref.py "<URL>" --video <파일> ` → cuts.json + sheet_*.jpg 를 Read 로 본다.
   - Higgsfield `video_analysis_create` (youtube_url) → `video_analysis_status` 폴링. 크레딧 차감이므로 매번 사용자 동의 후 실행. 결과 장면 목록을 analysis.md 에 반영.
   - 둘 다 없으면 썸네일 + 자막 + 메타만으로 분석하고, analysis.md 의 "분석 경로" 에 한계를 적는다.
3. `references/<폴더>/analysis.md` 를 TEMPLATE 항목대로 채운다. 숫자(길이, 컷 수, 평균 컷 길이, 좋아요율)를 반드시 기입.
4. `style/STYLE_GUIDE.md` 갱신: 새로 확인된 패턴만 추가, 근거 폴더명 태그, 변경 기록 표에 한 줄.
   - 레퍼런스 2개 이상에서 반복되면 ✅, 1개면 🧪.
5. `references/INDEX.md` 표에 한 줄 추가 (날짜, 제목, 채널, 길이, 조회수, 좋아요율, 핵심 한 줄).
6. 커밋 후 지정 브랜치에 push. 사용자에게는 핵심 발견 3~5개 + 스타일 가이드 변경점만 보고.

주의: 특정 기존 작품의 캐릭터·그림체를 그대로 복제하는 가이드는 쓰지 않는다. 연출 공식·리듬·소재 패턴을 추출한다.
