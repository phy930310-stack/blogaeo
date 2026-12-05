# blogaeo — 작업 컨텍스트

SBS아카데미게임학원 대전점 블로그(네이버 + 티스토리)를 AEO 기준으로 운영하는 저장소입니다.

- 답변은 한국어 격식체(합쇼체). 불확실한 정보는 추측임을 밝힌다.
- 글 작성: `/aeo-blog 키워드` 또는 `/aeo-blog 다음` → `.claude/skills/aeo-blog/SKILL.md`
- 브랜드·연락처(NAP)·입시 포지셔닝(포트폴리오&면접 전형 중심): `brand/profile.md` / 티스토리 설정·카테고리·열린 항목: `brand/tistory.md`
- 이미지 디자인 원칙(카드뉴스·썸네일·인포그래픽): `.claude/skills/frontend-design/` (적용규칙.md 먼저)
- 마케팅 채널(상담 폼·인스타) 인수인계: `docs/인수인계_마케팅채널.md` (로컬 세션은 이 파일부터)
- 인스타그램 운영: `instagram/` (README.md, build_*.py, publish.py) / 채널 계획: `brand/channels.md`
- 키워드 데이터·주제 계획: `keywords/` (clusters.md, used.csv)
- 티스토리 업로드: 사용자 PC에서 `tools/tistory-uploader` (비공개 저장까지만)
- 지어낸 학원 정보(강사진·합격률·수강료·책임자) 금지. 글 삭제·주소 형식 변경·결제/광고 연동은 사용자 확인 후에만.
- 하위 작업 모델(2026-12-05 사용자 지시): 원고 작성(티스토리·네이버 본문 초안)·윤문·검수 같은 하위 작업은 `fork`로 띄우지 않는다. fork는 메인 모델(Fable)을 그대로 써서 이번 주 Fable 사용량의 약 10%(7.1M)를 차지했다. 대신 `Agent`에 `subagent_type` "general-purpose"(윤문은 "humanize-monolith"), `model` "opus", `effort` "high"를 지정한다. fork가 아니므로 대화 맥락을 모르니 브리프에 주제·키워드, 이 파일과 `.claude/skills/aeo-blog/SKILL.md`·`brand/profile.md` 경로, 관련 메모리 파일 경로, 출력 파일 경로·형식을 모두 적는다. 주제 선정·최종 검토·업로드 판단은 메인이 한다.
- 매 작업 후 커밋·push하고, 결과물은 zip으로 사용자에게 전달한다(클라우드 세션은 종료 시 파일이 사라짐).
