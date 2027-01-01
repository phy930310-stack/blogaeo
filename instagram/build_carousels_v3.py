"""카드뉴스 v3 — 어두운 '창' 틀 (2026-12-11).

사용: python -X utf8 instagram/build_carousels_v3.py && node .claude/skills/aeo-blog/scripts/render.mjs instagram/assets v2_39_
파일 이름은 publish.py가 찾는 v2_NN_MM 그대로 쓴다(instagram/assets/v2_39_01.png ~ 06.png).

2026-12-11 사용자 의견("디자인이 구리다")과 팀 직원 릴스(어두운 바탕 · 창 테두리 · 색 강조)를 보고 바꾼 틀. 릴스 틀(build_reel_v3.py)과 짝.
- 바탕: 어두운 남색 + 옅은 격자 + 모서리 빛. 위에는 창 머리줄(점 세 개 · 학원 이름 · 장 번호).
- 장마다 '// 꼬리표' 한 줄 + 큰 제목(색 강조 한 곳) + 줄 목록. 초록 = 긍정·핵심, 주황 = 주의·기한, 파랑 = 정보.
- v2 규칙은 그대로: 표지는 상황 + 질문 + 큰 숫자, 마지막 장은 저장·상담, 수치는 확인한 글에서만.
"""
from build_assets import SRC, page

BG, INK, SUB = "#0A0F1E", "#F3F6FF", "rgba(243,246,255,.66)"
GREEN, BLUE, ORANGE = "#3BE38F", "#5CB3FF", "#FF7A45"
LINE = "rgba(255,255,255,.11)"

CSS = f"""
.canvas{{background:{BG};color:{INK}}}
.bgsvg{{position:absolute;left:0;top:0}}
.mono{{font-family:Consolas,'Cascadia Mono','D2Coding',P}}
.g{{color:{GREEN}}} .b{{color:{BLUE}}} .o{{color:{ORANGE}}}
.bar{{position:absolute;left:0;right:0;top:0;height:92px;padding:0 48px;display:flex;align-items:center;gap:13px;
  background:rgba(255,255,255,.045);border-bottom:2px solid rgba(255,255,255,.08);font-size:27px;font-weight:700;letter-spacing:-.3px}}
.bar i{{width:18px;height:18px;border-radius:50%}}
.bar b{{margin-left:12px}}
.bar span{{margin-left:auto;font-size:26px;color:{GREEN};letter-spacing:1px}}
.in{{position:absolute;left:84px;right:84px;top:92px;bottom:0;padding:54px 0 58px;display:flex;flex-direction:column}}
.kick{{font-size:34px;font-weight:600;color:{GREEN};letter-spacing:-.2px}}
h1{{font-weight:800;letter-spacing:-3.4px;line-height:1.14;margin-top:18px}}
.win{{margin-top:44px;padding:40px 46px 44px;border-radius:30px;background:rgba(255,255,255,.05);border:2px solid rgba(92,179,255,.5)}}
.win .lab{{font-size:29px;font-weight:600;color:{BLUE}}}
.win p{{font-size:40px;font-weight:600;letter-spacing:-.8px;color:{SUB}}}
.li{{display:flex;align-items:center;gap:30px;padding:31px 0;border-bottom:2px solid {LINE}}}
.li .n{{flex:none;width:200px;font-size:33px;font-weight:600;color:{SUB};letter-spacing:-.4px}}
.li .n.num{{width:74px;font-size:40px;color:{BLUE}}}
.li b{{display:block;font-size:48px;font-weight:800;letter-spacing:-1.6px;line-height:1.2}}
.li em{{display:block;font-style:normal;margin-top:6px;font-size:30px;font-weight:500;color:{SUB};letter-spacing:-.5px}}
.li .big{{flex:none;width:250px;font-size:112px;font-weight:800;letter-spacing:-5px;line-height:1}}
.li .big small{{font-size:46px;letter-spacing:-1px;margin-left:4px}}
.li.dim b,.li.dim .big{{color:rgba(243,246,255,.38)}}
.body{{font-size:40px;line-height:1.46;font-weight:600;letter-spacing:-.8px}}
.small{{font-size:27px;line-height:1.5;color:{SUB};font-weight:500;letter-spacing:-.3px}}
.foot{{margin-top:auto;display:flex;align-items:center;justify-content:space-between}}
.foot img{{height:32px;display:block}}
.foot span{{font-size:27px;color:{SUB};font-weight:600}}
.cta{{align-self:flex-start;margin-top:48px;padding:22px 50px 26px;border-radius:999px;background:{BLUE};color:#06121A;font-size:46px;font-weight:800;letter-spacing:-1.1px}}
"""

BGSVG = f"""<svg class="bgsvg" width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg"><defs>
<pattern id="gr" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="rgba(255,255,255,.04)" stroke-width="2"/></pattern>
<radialGradient id="ga" cx="90%" cy="4%" r="64%"><stop offset="0" stop-color="#2243A8" stop-opacity=".8"/><stop offset="1" stop-color="#2243A8" stop-opacity="0"/></radialGradient>
<radialGradient id="gb" cx="2%" cy="92%" r="52%"><stop offset="0" stop-color="#0F7A5C" stop-opacity=".42"/><stop offset="1" stop-color="#0F7A5C" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1350" fill="url(#ga)"/><rect width="1080" height="1350" fill="url(#gb)"/><rect width="1080" height="1350" fill="url(#gr)"/></svg>"""


def frame(n, body, total=6):
    tail = "옆으로 넘겨 보세요 →" if n == 1 else ("@sbs_game_daejeon" if n == total else "대전점")
    bar = ('<div class="bar"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i>'
           f'<b>SBS아카데미게임학원 대전점</b><span class="mono">{n:02d}/{total:02d}</span></div>')
    foot = f'<div class="foot"><img src="logo/SBS아카데미게임학원_White.png" alt="SBS아카데미게임학원"><span>{tail}</span></div>'
    return page(1080, 1350, f'{BGSVG}{bar}<div class="in">{body}{foot}</div>', CSS)


def kick(text):
    return f'<div class="kick"><span class="mono">//</span> {text}</div>'


def row(label, title, note="", tone="", num=False):
    t = f' class="{tone}"' if tone else ""
    e = f"<em>{note}</em>" if note else ""
    return f'<div class="li"><span class="n{" num mono" if num else ""}">{label}</span><div><b{t}>{title}</b>{e}</div></div>'


def count(label, num, unit, title, note, tone="g", dim=False):
    return (f'<div class="li{" dim" if dim else ""}"><span class="n" style="width:150px">{label}</span>'
            f'<span class="big {"" if dim else tone}">{num}<small>{unit}</small></span><div><b style="font-size:40px">{title}</b><em>{note}</em></div></div>')


# ───────────────────────── 39 내신 낮은데, 웹툰과 갈 수 있나요? (2026-12-11, 6장) ─────────────────────────
# 근거: posts/2026-12-10_웹툰학과-입시-고2-겨울방학 — 청강대 2028학년도 입학전형 시행계획(2026.4: 웹툰만화콘텐츠 면접전형 수시 1차 40명·정시 30명,
#   면접 100%·교과 성적 미반영, 수시 2차 모집 없음), 청강대 2027학년도 모집요강 면접고사(A4 30매 JPG, 손그림 50% 이상, 면접 날 실물 지참,
#   디지털 페이지에 프로그램명), 2027 수시 1차 웹툰 면접전형 40명 모집 459명 지원 11.48:1(2026-10-01 09시 중간 집계). 겨울방학 다섯 단계는 작성자 의견.
# 70명은 40 + 30을 더한 수(시행계획에 합계로 적힌 숫자는 아님 — 장 안에 두 줄로 나눠 보여 준다).
WX1 = f"""
{kick("내신이 낮은 예비 고3")}
<h1 style="font-size:150px;letter-spacing:-7px;line-height:1.06;margin-left:-6px">웹툰과,<br>갈 수 있나요?</h1>
<div class="win"><p class="lab mono">청강대 웹툰만화콘텐츠 · 2028학년도 계획</p>
<div class="g" style="margin-top:14px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">면접 100%</div>
<p style="margin-top:16px">면접전형은 교과 성적을 반영하지 않아요.</p></div>
<p class="body" style="margin-top:38px;color:{SUB}">몇 명을 뽑고 뭘 내는지 담았어요.</p>
"""

WX2 = f"""
{kick("면접전형 모집인원")}
<h1 style="font-size:88px">내신을 안 보는 자리,<br><span class="g">70명</span>이에요.</h1>
<div style="margin-top:30px">
{count("수시 1차", "40", "명", "면접 100%", "교과 성적 미반영")}
{count("정시", "30", "명", "면접 100%", "교과 성적 미반영")}
{count("수시 2차", "0", "명", "모집 없음", "이 전공은 2028 계획에 없어요", dim=True)}
</div>
<p class="small" style="margin-top:30px">청강대 2028학년도 입학전형 시행계획(2026.4) 기준이에요.<br>확정 모집요강은 2027년 5월 이후에 나와요.</p>
"""

WX3 = f"""
{kick("2027학년도 요강의 포트폴리오")}
<h1 style="font-size:88px">포트폴리오 절반은<br><span class="o">손그림</span>이에요.</h1>
<div style="margin-top:26px">
{row("분량", "A4 30매", "이미지(JPG)로 올려요")}
{row("손그림", "분량의 50% 이상", "수작업 결과물(핸드드로잉)", "o")}
{row("면접 날", "손그림 실물을 가져가요")}
{row("디지털 작업", "페이지마다 프로그램명", "생성형 AI를 썼다면 그것도 적어요")}
</div>
<p class="small" style="margin-top:28px">2028학년도 제출물은 아직 안 나왔어요.<br>그때까지는 2027학년도 요강이 기준이에요.</p>
"""

WX4 = f"""
{kick("2027학년도 수시 1차 면접전형")}
<h1 style="font-size:96px">쉽지는 않아요.</h1>
<div class="o" style="margin-top:50px;font-size:216px;line-height:1;font-weight:800;letter-spacing:-9px;white-space:nowrap;margin-left:-6px">11.48<span style="font-size:120px;letter-spacing:-2px"> : 1</span></div>
<div style="margin-top:44px">
{row("모집", "40명")}
{row("지원", "459명")}
</div>
<p class="body" style="margin-top:40px">그래서 작품을 일찍 시작해요.</p>
<p class="small" style="margin-top:22px">학교가 공개한 2026.10.1 오전 9시 중간 집계예요.<br>최종 경쟁률은 아니에요.</p>
"""

WX5 = f"""
{kick("고2 겨울방학 다섯 단계")}
<h1 style="font-size:84px">방학이 끝날 때<br><span class="g">원고 한 편</span>이 남게.</h1>
<div style="margin-top:20px">
{row("01", "요강 조건 옮겨 적기", "", "", True)}
{row("02", "짧은 이야기 하나 정하기", "", "", True)}
{row("03", "콘티와 밑그림은 종이에", "", "", True)}
{row("04", "원고 끝까지 그리기", "컷 수를 줄여서라도 끝내요", "g", True)}
{row("05", "1분 설명 연습", "", "", True)}
</div>
<p class="small" style="margin-top:24px">순서는 저희가 권하는 방법이에요.</p>
"""

WX6 = f"""
<div class="kick mono">$ ./start --first-webtoon</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>방학 첫 주에<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">그려 둔 그림을 가져오세요.<br>겨울방학에 그릴 원고 범위를 같이 정해요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# ───────────────────────── 40 포폴 냈으면 끝일까요? (2026-12-12, 6장) ─────────────────────────
# 근거: 청강문화산업대 2027학년도 모집요강(2026-12-12 메인이 쪽을 이미지로 열어 직접 읽음)
#   p.29 전형방법 — 수시 1차 면접전형(게임 포함) 면접 100, 평가방법 "학교생활기록부(비교과) 및 포트폴리오(필수)"
#   p.39 면접전형 면접고사 — "제출서류를 바탕으로 한 1인당 15분 내외 인터뷰", 게임은 1차 서류심사로 모집인원의 2배수 선발 뒤 2차 면접, 시간 예약제(접수 마감 후 공지)
#   p.40 포트폴리오 구성(게임, 택 1) — A형 게임기획(게임창작기획서) · B형 게임 그래픽(초기 구상부터 최종 완성까지 단계별 작업 과정 이미지 필수)
#        · C형 게임 프로그래밍(핵심 소스 코드, 기술 명세서) · D형 게임QA&비즈니스(상용 게임 역기획서와 테스트 케이스)
# 4·5장의 '세 가지'와 기록 순서는 작성자 권고(요강에 적힌 질문이 아님) — 장 안에 밝힘.
IV1 = f"""
{kick("포트폴리오·면접 전형")}
<h1 style="font-size:150px;letter-spacing:-7px;line-height:1.06;margin-left:-6px">포폴 냈으면<br>끝일까요?</h1>
<div class="win"><p class="lab mono">청강대 게임 면접전형 · 2027학년도 요강</p>
<div class="o" style="margin-top:14px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">면접 15분</div>
<p style="margin-top:16px">1인당 15분 내외로 인터뷰를 해요.</p></div>
<p class="body" style="margin-top:38px;color:{SUB}">어떻게 진행되고 뭘 준비하는지 담았어요.</p>
"""

IV2 = f"""
{kick("면접전형 진행 순서")}
<h1 style="font-size:88px">서류로 먼저 거르고<br><span class="g">면접</span>을 봐요.</h1>
<div style="margin-top:26px">
{row("1차", "서류 심사", "모집인원의 2배수를 뽑아요")}
{row("2차", "면접", "1인당 15분 내외 인터뷰", "g")}
{row("반영 비율", "면접 100%", "학생부 비교과와 포트폴리오(필수)로 평가")}
{row("시간", "예약제로 운영", "예약 방법은 접수 마감 뒤에 공지")}
</div>
<p class="small" style="margin-top:28px">청강대 2027학년도 모집요강의 게임 면접전형 기준이에요.<br>2028학년도 요강이 나오면 다시 확인하세요.</p>
"""

IV3 = f"""
{kick("면접의 바탕")}
<h1 style="font-size:88px">질문은 <span class="b">낸 서류</span>를<br>바탕으로 해요.</h1>
<div style="margin-top:26px">
{row("기획", "게임창작기획서")}
{row("그래픽", "작업 과정 이미지 필수", "구상부터 완성까지 단계별로", "b")}
{row("프로그래밍", "핵심 코드와 기술 명세서")}
{row("QA·비즈", "역기획서와 테스트 케이스")}
</div>
<p class="small" style="margin-top:28px">게임 전공 포트폴리오는 네 유형 중 하나를 골라 내요.<br>2027학년도 요강의 포트폴리오 구성 기준이에요.</p>
"""

IV4 = f"""
{kick("저희가 권하는 준비")}
<h1 style="font-size:92px">작품마다<br><span class="o">세 가지</span>를 말해 봐요.</h1>
<div style="margin-top:30px">
{row("01", "왜 만들었나", "만들게 된 이유와 의도", "", True)}
{row("02", "어떻게 만들었나", "과정과 내가 맡은 부분", "", True)}
{row("03", "뭐가 아쉬웠나", "다음에 고칠 곳", "", True)}
</div>
<p class="body" style="margin-top:40px">말로 안 나오면 아직 준비가 덜 된 거예요.</p>
<p class="small" style="margin-top:22px">요강에 적힌 질문이 아니에요. 저희가 권하는 연습이에요.</p>
"""

IV5 = f"""
{kick("겨울방학부터")}
<h1 style="font-size:88px">만들면서<br><span class="g">기록</span>을 남겨요.</h1>
<div style="margin-top:22px">
{row("01", "시작할 때 의도 한 줄 적기", "", "", True)}
{row("02", "중간 과정 저장하기", "스케치, 고치기 전 화면, 버린 안", "", True)}
{row("03", "끝나면 아쉬운 점 적기", "", "", True)}
{row("04", "1분 설명을 소리 내어 해 보기", "", "g", True)}
</div>
<p class="small" style="margin-top:26px">순서는 저희가 권하는 방법이에요.</p>
"""

IV6 = f"""
<div class="kick mono">$ ./start --explain-my-work</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>작품 끝낼 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">만든 작품을 가져오세요.<br>어디까지 설명되는지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# ───────────────────────── 41 게임 포폴, 뭘 넣어야 하죠? (2026-12-14, 6장) ─────────────────────────
# 근거: 직군별 '공고가 적은 세 가지'는 우리 글 네 편에서 확인한 것 —
#   posts/2026-11-20(게임잡 캐릭터 원화 공고 3건: 인체 구조와 비례·구도와 연출·캐릭터 시트), posts/2026-12-01(3D 모델러 공고 3건: 격자선·텍스처 맵·엔진 화면으로 묶어 냄),
#   posts/2026-11-25(기획 공고 3건: 기획 의도 문서·스프레드시트 수치·엔진), posts/2026-11-23(프로그래머 공고 3건: 직접 쓴 소스 코드·설명 문서·제출 형태).
# 작품 이미지: 대전점 홈페이지 포트폴리오 보관함(images/portfolio, 2026-12-12 사용자 지시) — 수강생 이름·작품 이름은 쓰지 않는다.
#   2장 concept_104_3 · 3장 graphic_208_8 · 4장 design_13328_6 · 5장 programming_10191_1 (index.csv '사용한 글'에 instagram_41 기록)
PF = "../../../images/portfolio/raw"


def shot(path, h=470, pos="center", fit="cover", bgc="#0B1022"):
    return (f'<div style="margin-top:26px;height:{h}px;border-radius:24px;overflow:hidden;border:2px solid rgba(255,255,255,.16);background:{bgc}">'
            f'<img src="{PF}/{path}" style="width:100%;height:100%;object-fit:{fit};object-position:{pos};display:block" alt=""></div>'
            '<p class="small" style="margin-top:12px;font-size:24px">SBS아카데미게임학원 대전점 홈페이지 포트폴리오 · 수강생 작품</p>')


def rows3(items):
    return '<div style="margin-top:6px">' + "".join(
        f'<div class="li" style="padding:19px 0"><span class="n num mono">{n}</span><div><b style="font-size:42px">{t}</b></div></div>' for n, t in items) + "</div>"


PF1 = f"""
{kick("게임 포트폴리오")}
<h1 style="font-size:150px;letter-spacing:-7px;line-height:1.06;margin-left:-6px">게임 포폴,<br>뭘 넣어야<br>하죠?</h1>
<div class="win"><p class="lab mono">원화 · 3D · 기획 · 프로그래밍</p>
<div class="o" style="margin-top:12px;font-size:118px;line-height:1.06;font-weight:800;letter-spacing:-5.5px;white-space:nowrap">분야마다 달라요</div>
<p style="margin-top:14px">수강생 작품으로 한 장씩 보여 드려요.</p></div>
"""

PF2 = f"""
{kick("원화 · 일러스트")}
<h1 style="font-size:84px">완성작 한 장으로는<br><span class="g">모자라요.</span></h1>
{shot("concept/104_3.jpg", 430, "center 18%")}
{rows3([("01", "인체 구조와 비례"), ("02", "구도와 연출"), ("03", "캐릭터 시트와 작업 과정")])}
"""

PF3 = f"""
{kick("3D 모델링")}
<h1 style="font-size:84px">렌더 이미지만<br><span class="b">내지 않아요.</span></h1>
{shot("graphic/208_8.jpg", 430, "center")}
{rows3([("01", "격자선이 보이는 화면"), ("02", "텍스처 맵"), ("03", "엔진에 올린 화면")])}
"""

PF4 = f"""
{kick("게임 기획")}
<h1 style="font-size:84px">아이디어 말고<br><span class="o">문서와 숫자</span>예요.</h1>
{shot("design/13328_6.jpg", 430, "center 30%", "cover", "#FFFFFF")}
{rows3([("01", "기획 의도를 적은 문서"), ("02", "계산식이 남은 수치 시트"), ("03", "엔진에서 돌려 본 결과")])}
"""

PF5 = f"""
{kick("게임 프로그래밍")}
<h1 style="font-size:84px">플레이 영상에<br><span class="g">코드</span>를 붙여요.</h1>
{shot("programming/10191_1.jpg", 430, "center 40%")}
{rows3([("01", "직접 쓴 소스 코드"), ("02", "왜 그렇게 짰는지 적은 문서"), ("03", "pdf나 주소로 정리한 제출본")])}
"""

PF6 = f"""
<div class="kick mono">$ ./start --my-portfolio</div>
<h1 style="font-size:118px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>내 분야 장만<br><span class="g">다시 보세요.</span></h1>
<p class="body" style="margin-top:40px;color:{SUB}">지금까지 만든 걸 가져오세요.<br>뭐가 비었는지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
<p class="small" style="margin-top:18px;font-size:24px">2~5장은 채용 공고의 요구를 제출물로 풀어 쓴 거예요. 2026년 11~12월 확인.</p>
"""

# ───────────────────────── 42 기획자 면접, 뭘 물어봤을까요? (2026-12-15, 6장) ─────────────────────────
# 근거: posts/2026-12-14_게임기획자-취업-인터뷰/작업보고서.md '글에 쓴 발언별 확인 표' — 본사 유튜브(SBS아카데미게임학원TV) 취업자 인터뷰 세 편
#   (YTeIW0IL0GQ 2024-02 · NtaXS5D5R-0 2024-11 · uBCRA1AKDCs 2024-12)의 화면 자막 띠에서 글자로 확인한 말만 쓴다.
#   첫 번째 분: "본인이 좋아하는 게임과, 좋아하는 게임 장르에 대해 질문을 받았습니다" · 요점만 정리해 답변 · 좋아하는 장르와 합류할 프로젝트 장르가 일치해 합격한 것 같다
#   두 번째 분(시나리오 기획): ①캐릭터를 만들 때 가장 중요한 것은? ②좋아하는 캐릭터와 그 이유 ③최근 재밌게 본 만화 or 애니메이션은? · 이유를 상세히 설명하고 캐릭터 분석도 대답 · 모의 면접으로 말하기 습관 개선
#   세 번째 분: ①기획 공부에 따른 게임 플레이 차이점 ②기획자로서 가장 중요하게 생각하는 것? ③기획 업무적으로 중요하게 생각하는 것? · 개발자의 시선 / 커뮤니케이션 / 시간 관리와 우선순위
#   준비: 첫 번째 분 "포트폴리오 작업에 열중", 두 번째 분 "게임 플레이 경험 정리 … 면접에서 질문을 이끌어 낼 수 있습니다", 세 번째 분 "수업을 들으며 포트폴리오를 꾸준히 제작"
# '질문 7개' = 1 + 3 + 3(첫 번째 분의 게임·장르 질문은 한 개로 셈). 인물·회사·게임·지점 이름은 쓰지 않는다. 세 분 모두 대전점이 아닌 다른 지점 수강생 — 5장과 캡션에 밝힌다.
QA1 = f"""
{kick("게임 기획자 취업")}
<h1 style="font-size:138px;letter-spacing:-6.5px;line-height:1.08;margin-left:-6px">기획자 면접,<br>뭘 물어봤을까요?</h1>
<div class="win"><p class="lab mono">본사 채널 취업자 인터뷰 세 편</p>
<div class="g" style="margin-top:14px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">질문 7개</div>
<p style="margin-top:16px">취업한 세 사람이 받았다고 말한 질문이에요.</p></div>
<p class="body" style="margin-top:38px;color:{SUB}">어떻게 답했는지도 같이 담았어요.</p>
"""

QA2 = f"""
{kick("첫 번째 분")}
<h1 style="font-size:88px">좋아하는 게임과<br><span class="g">장르</span>를 물었어요.</h1>
<div style="margin-top:26px">
{row("질문", "좋아하는 게임과 장르")}
{row("답", "요점만 간략하게 정리", "", "g")}
{row("본인 생각", "장르가 맞아서 붙은 것 같다", "좋아하는 장르가 합류할 프로젝트와 같았대요")}
</div>
<p class="body" style="margin-top:40px">좋아하는 게임은 미리 정리해 둬요.</p>
<p class="small" style="margin-top:22px">한 사람의 경험이에요. 회사마다 묻는 게 달라요.</p>
"""

QA3 = f"""
{kick("두 번째 분 · 시나리오 기획")}
<h1 style="font-size:88px">질문 셋이 모두<br><span class="b">캐릭터</span>였어요.</h1>
<div style="margin-top:22px">
{row("01", "캐릭터를 만들 때<br>가장 중요한 것은?", "", "", True)}
{row("02", "좋아하는 캐릭터와 그 이유", "", "", True)}
{row("03", "최근 재밌게 본<br>만화나 애니메이션은?", "", "", True)}
</div>
<p class="body" style="margin-top:34px">답에는 이유와 캐릭터 분석까지 붙였대요.</p>
"""

QA4 = f"""
{kick("세 번째 분")}
<h1 style="font-size:88px">기획자로서의<br><span class="o">생각</span>을 물었어요.</h1>
<div style="margin-top:22px">
{row("01", "기획을 배운 뒤 달라진 플레이", "개발자의 시선으로 보게 됐다고 답했대요", "", True)}
{row("02", "기획자로서 가장 중요한 것", "커뮤니케이션이라고 답했대요", "", True)}
{row("03", "기획 업무에서 중요한 것", "시간 관리와 우선순위라고 답했대요", "", True)}
</div>
<p class="small" style="margin-top:28px">질문 제목은 인터뷰 영상의 화면 자막을 줄여 적었어요.</p>
"""

QA5 = f"""
{kick("세 사람이 준비한 것")}
<h1 style="font-size:88px">준비의 중심은<br><span class="g">포트폴리오</span>였어요.</h1>
<div style="margin-top:22px">
{row("첫 번째 분", "포트폴리오 작업에 열중")}
{row("두 번째 분", "게임 플레이 경험 정리", "면접에서 질문을 이끌어 낼 수 있대요", "g")}
{row("세 번째 분", "수업을 들으며 꾸준히 제작")}
</div>
<p class="body" style="margin-top:32px">두 번째 분은 모의 면접으로<br>말하기 습관도 고쳤대요.</p>
<p class="small" style="margin-top:20px">2024년에 공개된 인터뷰예요.<br>세 분 모두 대전점이 아닌 다른 지점 수강생이에요.</p>
"""

QA6 = f"""
<div class="kick mono">$ ./start --my-interview</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>면접 전날<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">쓰던 기획서를 가져오세요.<br>면접에서 어떻게 설명할지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# ---------- 43 「AI가 그리는데, 원화가 준비해도 될까요?」 (2026-12-17) ----------
# 근거: posts/2026-12-15_게임-원화가-AI-시대/작업보고서.md 의 공고 집계 표(채용 사이트 원화 직무 목록 1쪽, 경력 '신입'·'무관' 16건, 2026-12-15 열람).
#   AI 표기 4건(업무·필수 역량 3, 우대만 1) · 미표기 12건 · 사용 금지 0건 · 표기 방법을 정한 공고 1건
#   포트폴리오 14건(필수 7·제출서류 4·필요시 3) · 기본기를 문장으로 적음 7건 · 과제·테스트 9건(전형 단계 2·필요하면 추가 7)
#   AI를 적은 공고 3건의 원문은 메인이 12-15에 다시 열어 대조함. 회사 이름은 쓰지 않는다. 준비 순서는 작성자 의견이라고 밝힌다.
AI1 = f"""
{kick("게임 원화가 × AI")}
<h1 style="font-size:124px;letter-spacing:-6px;line-height:1.08;margin-left:-5px">AI가 그리는데,<br>원화가 준비해도<br>될까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 원화 공고</p>
<div class="o" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">16건</div>
<p style="margin-top:14px">12월 15일에 하나씩 열어 읽었어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">AI를 적은 공고는 몇 건이었을까요?</p>
"""

AI2 = f"""
{kick("AI를 적은 공고")}
<h1 style="font-size:88px">16건 중<br><span class="g">4건</span>이었어요.</h1>
<div style="margin-top:26px">
{row("12건", "AI를 한 줄도 적지 않음", "업무·자격·우대 어디에도 없었어요", "g")}
{row("3건", "업무나 필수 역량에 적음")}
{row("1건", "우대 사항에만 적음")}
</div>
<p class="body" style="margin-top:36px">AI 사용을 금지한 공고는 없었어요.</p>
<p class="small" style="margin-top:20px">채용 사이트 한 곳의 목록 1쪽만 본 작은 표본이에요.</p>
"""

AI3 = f"""
{kick("AI를 적은 네 건")}
<h1 style="font-size:88px">AI는 <span class="b">도구</span>로<br>적혀 있었어요.</h1>
<div style="margin-top:22px">
{row("01", "AI를 활용한 콘셉트 제시", "", "", True)}
{row("02", "AI 툴로 작업 효율 높이기", "", "", True)}
{row("03", "AI 활용 아트 작업 경험", "우대 사항이에요", "", True)}
</div>
<p class="body" style="margin-top:34px">한 공고는 AI를 쓴 단계와<br>직접 작업한 부분을 나눠 적으라고 했어요.</p>
<p class="small" style="margin-top:20px">공고 문장을 어구로 줄여 적었어요.</p>
"""

AI4 = f"""
{kick("빠지지 않는 요구")}
<h1 style="font-size:88px"><span class="o">14건</span>이<br>포트폴리오를 받았어요.</h1>
<div style="margin-top:22px">
{row("14건", "포트폴리오 제출", "필수 7 · 제출서류 4 · 필요시 3", "o")}
{row("7건", "기본기를 문장으로 적음", "인체·구도·투시·색")}
{row("9건", "과제나 테스트를 적음", "전형 단계 2 · 필요하면 추가 7")}
</div>
<p class="body" style="margin-top:32px">그림 실력을 직접 보는 단계가<br>남아 있어요.</p>
"""

AI5 = f"""
{kick("저희가 권하는 순서")}
<h1 style="font-size:88px">그림이 먼저,<br><span class="g">AI는 마지막</span>이에요.</h1>
{rows3([("01", "인체·구도·투시·색 기본기"), ("02", "지원할 화풍으로 시트와 완성작"), ("03", "러프·선화·채색 단계별 파일"), ("04", "AI는 보조로, 쓰면 표기")])}
<p class="small" style="margin-top:26px">순서는 공고를 읽고 정리한 저희 의견이에요.<br>지원 전에 공고 원문을 꼭 다시 확인하세요.</p>
"""

AI6 = f"""
<div class="kick mono">$ ./start --draw-first</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>포폴 짤 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">그리던 그림을 그대로 가져오세요.<br>어디부터 채울지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# ---------- 44 「게임 시나리오, 글만 잘 쓰면 될까요?」 (2026-12-18) ----------
# 근거: posts/2026-12-17_게임-시나리오-작가-되는-법/작업보고서.md 4절 집계표(채용 사이트 게임기획 직무 목록의 시나리오 계열 28건 중 신입·무관 11건, 2026-12-17 열람).
#   세계관·설정 9 · 대사·대본 7 · 퀘스트·이벤트 7 · 문서 작성 6(업무·자격) · 게임 시스템·플레이 이해 6(우대 1 포함) · 전공 요구 0(11건 모두 학력무관)
#   포트폴리오 9(필수 5·제출서류 4) · 글 샘플을 콕 집은 공고 3(필수·제출) · 과제·테스트 4
#   인용: #1 "글만 쓸 줄 알았지, 게임 기획과 물리적 기획 작업에 대한 이해가 없는 분은 지원하지 말아주세요." / #4 "'대사집 형태'의 스토리 에피소드 첨부"
#   집계는 12-17 서브에이전트, 메인은 본문에 인용한 공고 3건 원문만 다시 열어 대조함. 회사 이름은 쓰지 않는다. 준비 순서는 12-17 글의 다섯 단계 중 넷(작성자 의견이라고 밝힘).
SC1 = f"""
{kick("게임 시나리오 작가")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">게임 시나리오,<br>글만 잘 쓰면<br>될까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 시나리오 공고</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">11건</div>
<p style="margin-top:14px">12월 17일에 하나씩 열어 읽었어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">공고는 글 말고 뭘 더 적었을까요?</p>
"""

SC2 = f"""
{kick("공고가 적은 일")}
<h1 style="font-size:88px"><span class="g">9건</span>이 세계관과<br>설정을 적었어요.</h1>
<div style="margin-top:26px">
{row("9건", "세계관·설정", "캐릭터 설정, 스토리 설계", "g")}
{row("7건", "대사·대본", "보이스 대사, 인게임 대본")}
{row("7건", "퀘스트·이벤트", "퀘스트 흐름, 이벤트 스크립트")}
</div>
<p class="small" style="margin-top:30px">채용 사이트 한 곳에서 모은 작은 표본이에요.</p>
"""

SC3 = f"""
{kick("글 말고 적힌 것")}
<h1 style="font-size:88px"><span class="b">문서</span>와 <span class="b">게임 이해</span>도<br>적혀 있었어요.</h1>
<div style="margin-top:22px">
{row("6건", "문서 작성", "설정을 문서로 정리해 전달")}
{row("6건", "게임 시스템·플레이 이해", "우대 1건 포함")}
{row("0건", "전공 요구", "11건 모두 학력 무관")}
</div>
<p class="body" style="margin-top:32px">한 공고는 글만 쓸 줄 아는 분은<br>지원하지 말아 달라고 적었어요.</p>
"""

SC4 = f"""
{kick("빠지지 않는 요구")}
<h1 style="font-size:88px"><span class="o">9건</span>이<br>포트폴리오를 받았어요.</h1>
<div style="margin-top:22px">
{row("9건", "포트폴리오 제출", "필수 5 · 제출서류 4", "o")}
{row("3건", "글 샘플을 콕 집음", "시나리오·대사 샘플")}
{row("4건", "과제나 테스트", "퀘스트 작성, 라이팅 과제")}
</div>
<p class="body" style="margin-top:32px">한 공고는 '대사집 형태'의<br>스토리 에피소드를 내라고 했어요.</p>
"""

SC5 = f"""
{kick("저희가 권하는 순서")}
<h1 style="font-size:88px">설정부터 쓰고,<br><span class="g">문서</span>로 옮겨요.</h1>
{rows3([("01", "세계관과 캐릭터 설정서 한 벌"), ("02", "대사집 한 편"), ("03", "퀘스트 문서로 옮기기"), ("04", "작은 게임에 넣어 보기")])}
<p class="small" style="margin-top:26px">순서는 공고를 읽고 정리한 저희 의견이에요.<br>지원 전에 공고 원문을 꼭 다시 확인하세요.</p>
"""

SC6 = f"""
<div class="kick mono">$ ./start --write-first</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>포폴 짤 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">쓰던 글을 그대로 가져오세요.<br>어떤 문서로 묶을지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# ---------- 45 「레벨 디자이너, 신입도 뽑을까요?」 (2026-12-20) ----------
# 근거: posts/2026-12-18_게임-레벨-디자이너-되는-법/작업보고서.md 4·5절(채용 사이트 게임기획 직무 목록, 2026-12-18 열람).
#   제목에 레벨·던전이 들어간 기획 공고 19건 중 경력 1년↑ 17(3년↑ 7·5년↑ 5 등), 신입·무관 2
#   업무에 레벨 일이 적힌 신입·무관 공고 14건: 포트폴리오 11(필수 2) · 엔진 경험 8(유니티 5·언리얼 3) · 플레이 경험·게임 분석 8
#   데이터 테이블·엑셀 7 · 기획 의도 문서 6 · 과제·테스트 명시 4(필요시 추가 2)
#   인용 #13(287863) "레벨 구성이나 몬스터 배치안을 작성하고, 기획 의도를 설명할 수 있으신 분" — 12-18 메인 원문 대조분.
#   준비 순서는 12-18 글 Q5 다섯 단계 중 넷(작성자 의견). 회사 이름은 쓰지 않는다.
LV1 = f"""
{kick("게임 레벨 디자이너")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">레벨 디자이너,<br>신입도<br>뽑을까요?</h1>
<div class="win"><p class="lab mono">제목에 '레벨·던전'이 들어간 기획 공고</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">19건</div>
<p style="margin-top:14px">12월 18일에 경력 칸을 하나씩 봤어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">맵 짜는 게 좋다면 어디서 시작할까요?</p>
"""

LV2 = f"""
{kick("제목만 보면")}
<h1 style="font-size:88px"><span class="o">17건</span>이<br>경력직이었어요.</h1>
<div style="margin-top:26px">
{row("17건", "경력 1년 이상", "3년↑ 7건, 5년↑ 5건", "o")}
{row("2건", "신입·경력 무관", "제목에 레벨이 붙은 공고 중")}
</div>
<p class="body" style="margin-top:32px">그런데 신입·무관 기획 공고를 열어 보니<br><b>14건</b>이 업무에 레벨 일을 적었어요.</p>
<p class="small" style="margin-top:22px">채용 사이트 한 곳에서 모은 작은 표본이에요.</p>
"""

LV3 = f"""
{kick("신입 공고 14건이 받은 것")}
<h1 style="font-size:88px"><span class="g">11건</span>이<br>포트폴리오를 받았어요.</h1>
<div style="margin-top:22px">
{row("11건", "포트폴리오 제출", "필수라고 적은 곳 2건", "g")}
{row("8건", "엔진 경험", "유니티 5 · 언리얼 3")}
{row("8건", "플레이 경험·게임 분석", "자격 5 · 우대 3")}
</div>
<p class="body" style="margin-top:32px">맵을 짜 봤다는 말보다<br>짠 레벨을 보여 주는 쪽이 낫다고 봐요.</p>
<p class="small" style="margin-top:22px">같은 14건에서 센 숫자라 항목이 겹쳐요.</p>
"""

LV4 = f"""
{kick("맵 말고 적힌 것")}
<h1 style="font-size:88px"><span class="b">숫자</span>와 <span class="b">문서</span>도<br>적혀 있었어요.</h1>
<div style="margin-top:22px">
{row("7건", "데이터 테이블·엑셀", "수치를 표로 다루는 일")}
{row("6건", "기획 의도를 문서로", "왜 그렇게 짰는지")}
{row("4건", "과제나 테스트", "필요하면 추가 2건 더")}
</div>
<p class="body" style="margin-top:32px">한 공고는 몬스터 배치안을 쓰고<br>기획 의도를 설명할 수 있는 분을 찾았어요.</p>
"""

LV5 = f"""
{kick("저희가 권하는 순서")}
<h1 style="font-size:88px">작은 레벨 하나를<br><span class="g">끝까지</span> 가져가요.</h1>
{rows3([("01", "좋아하는 레벨을 배치도로 뜯어보기"), ("02", "종이에 내 레벨 짜기"), ("03", "엔진에서 회색 상자로 세우기"), ("04", "남에게 시켜 보고 고친 이유 적기")])}
<p class="small" style="margin-top:26px">순서는 공고를 읽고 정리한 저희 의견이에요.<br>지원 전에 공고 원문을 꼭 다시 확인하세요.</p>
"""

LV6 = f"""
<div class="kick mono">$ ./start --map-first</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>맵 짤 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">종이에 그린 맵도 그대로 가져오세요.<br>어디부터 채울지 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# --- 46 유니티 신입 공고 8건 (12-20 티스토리 글 집계, 2026-12-20 열람, 작은 표본·저희 의견) ---
#   제목에 Unity가 들어간 프로그래머 공고 9건 중 3년↑ 6 / 신입·무관 8건 중 제목에 엔진 이름 없음 6
#   포트폴리오나 코드 7, 코드·GitHub 6(필수 2), 직접 짠 부분 밝히기 4 / C# 6, 완성·출시·라이브 4, CS 기초 3
#   인용 287387 "유니티 C#으로 게임을 끝까지 만들어 본 분" — 12-20 메인 원문 대조분. 회사 이름은 쓰지 않는다.
UN1 = f"""
{kick("유니티 클라이언트 프로그래머")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">유니티 신입,<br>뭘 보여<br>줘야 할까요?</h1>
<div class="win"><p class="lab mono">유니티로 개발하는 신입·경력 무관 공고</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">8건</div>
<p style="margin-top:14px">12월 20일에 한 건씩 열어 봤어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">C#은 배웠는데 다음이 막막하다면요.</p>
"""

UN2 = f"""
{kick("제목만 보면")}
<h1 style="font-size:88px"><span class="o">6건</span>이<br>3년 이상이었어요.</h1>
<div style="margin-top:26px">
{row("6건", "3년 이상 요구", "제목에 유니티가 들어간 9건 중", "o")}
{row("6건", "제목에 엔진 이름 없음", "신입·무관 8건 중")}
</div>
<p class="body" style="margin-top:32px">신입 자리는 제목에 유니티가 없는 공고에<br>많이 숨어 있었어요. <b>본문을 열어 보세요.</b></p>
<p class="small" style="margin-top:22px">채용 사이트 한 곳에서 모은 작은 표본이에요.</p>
"""

UN3 = f"""
{kick("신입·무관 8건이 받은 것")}
<h1 style="font-size:88px"><span class="g">7건</span>이<br>포트폴리오나 코드를<br>받았어요.</h1>
<div style="margin-top:22px">
{row("6건", "코드·GitHub", "필수라고 적은 곳 2건", "g")}
{row("4건", "직접 짠 부분 밝히기", "내가 맡은 기능을 적어 달라고")}
</div>
<p class="body" style="margin-top:32px">강의 따라 만든 결과물보다<br>내가 짠 코드를 보여 주는 쪽이 낫다고 봐요.</p>
<p class="small" style="margin-top:22px">같은 8건에서 센 숫자라 항목이 겹쳐요.</p>
"""

UN4 = f"""
{kick("공고가 적은 실력")}
<h1 style="font-size:88px"><span class="b">C#</span>과<br><span class="b">끝까지 만든 게임</span>.</h1>
<div style="margin-top:22px">
{row("6건", "C#", "자격이나 우대에")}
{row("4건", "완성·출시·라이브 경험", "끝까지 가 본 경험")}
{row("3건", "CS 기초", "전공·자료구조·알고리즘")}
</div>
<p class="body" style="margin-top:32px">한 공고는 유니티 C#으로<br>게임을 끝까지 만들어 본 분을 찾았어요.</p>
"""

UN5 = f"""
{kick("저희가 권하는 순서")}
<h1 style="font-size:88px">작은 게임 하나를<br><span class="g">끝까지</span> 만들어요.</h1>
{rows3([("01", "가고 싶은 공고 세 건 고르기"), ("02", "C# 기초와 유니티 기본기"), ("03", "시작부터 끝 화면까지 빌드하기"), ("04", "코드는 GitHub, 설명은 영상으로")])}
<p class="small" style="margin-top:26px">순서는 공고를 읽고 정리한 저희 의견이에요.<br>지원 전에 공고 원문을 꼭 다시 확인하세요.</p>
"""

UN6 = f"""
<div class="kick mono">$ ./build --finish-one</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>코드 짤 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">만들다 만 게임도 그대로 가져오세요.<br>어디까지 끝낼지 같이 정해요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# --- 47 언리얼 신입 공고 4건 (12-21 티스토리 글 집계, 2026-12-21 열람, 작은 표본·저희 의견) ---
#   언리얼 게임 공고 14건 중 연차 요구 12 / 신입·무관 표본 4: C++·언리얼 경험 4, 포트폴리오 4, 실무 면접 4, 블루프린트 0
#   우대 출시·라이브 4, 멀티 3, 최적화 3. 인용 3개(285547·232535)는 12-21 메인 원문 대조분. 회사 이름은 쓰지 않는다.
UR1 = f"""
{kick("언리얼 클라이언트 프로그래머")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">언리얼 신입,<br>자리가<br>있긴 할까요?</h1>
<div class="win"><p class="lab mono">언리얼로 개발하는 게임 공고</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">14건</div>
<p style="margin-top:14px">12월 21일에 한 건씩 열어 봤어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">언리얼로 취업하고 싶은데 막막하다면요.</p>
"""

UR2 = f"""
{kick("경력 칸만 보면")}
<h1 style="font-size:88px"><span class="o">12건</span>이<br>연차를 적었어요.</h1>
<div style="margin-top:26px">
{row("12건", "1년~10년 이상 요구", "언리얼 게임 공고 14건 중", "o")}
{row("4건", "신입·경력 무관", "회사 채용 페이지까지 찾아 모은 수")}
</div>
<p class="body" style="margin-top:32px">신입 자리가 아예 없진 않아요.<br><b>대신 찾아다녀야 보여요.</b></p>
<p class="small" style="margin-top:22px">채용 사이트와 회사 페이지에서 모은 작은 표본이에요.</p>
"""

UR3 = f"""
{kick("경력 무관이어도")}
<h1 style="font-size:88px"><span class="g">4건 모두</span><br>개발 경험을<br>물었어요.</h1>
<div style="margin-top:22px">
{row("4건", "C++와 언리얼 개발 경험", "자격 요건에", "g")}
{row("1건", "개인·팀 프로젝트 포함", "학생 때 만든 것도 경험으로")}
</div>
<p class="body" style="margin-top:32px">경력은 없어도 되지만<br>만들어 본 건 있어야 한다는 뜻이에요.</p>
"""

UR4 = f"""
{kick("우대 사항에 나온 것")}
<h1 style="font-size:88px"><span class="b">멀티플레이</span>와<br><span class="b">최적화</span>.</h1>
<div style="margin-top:22px">
{row("4건", "출시·라이브 경험", "끝까지 가 본 경험")}
{row("3건", "멀티플레이·네트워크", "한 공고는 데디 서버 멀티플레이")}
{row("3건", "최적화·프로파일링", "개선 결과를 숫자로")}
</div>
<p class="body" style="margin-top:32px">블루프린트를 적은 공고는 <b>0건</b>이었어요.<br>C++ 코드로 보여 줄 부분이 필요해요.</p>
"""

UR5 = f"""
{kick("면접에서 다시 보는 것")}
<h1 style="font-size:88px">포트폴리오를<br><span class="g">면접에서</span> 또 봐요.</h1>
<div style="margin-top:22px">
{row("4건", "포트폴리오 제출", "필수 1건 · 이력서 혹은 1건", "g")}
{row("4건", "실무 면접 단계", "서류 다음에 실무진이 직접")}
</div>
<p class="body" style="margin-top:32px">한 공고는 실무 면접에서<br>포트폴리오를 함께 본다고 적었어요.<br><b>내가 짠 부분을 말로 설명할 준비</b>가 필요해요.</p>
"""

UR6 = f"""
<div class="kick mono">$ ./build --cpp --multiplayer</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>포트폴리오 짤 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">블루프린트로 만든 게임도 가져오세요.<br>C++로 옮길 부분부터 같이 정해요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# --- 48 원화 신입 공고 10건 (12-22 티스토리 글 표본 11건에서 여러 아트 업무를 묶은 인턴 공고 1건을 뺌, 2026-12-23 메인이 원문 재확인, 작은 표본·저희 의견) ---
#   포트폴리오 언급 10(필수 6, 제출서류 3, 필요시 1), 장수 지정 0 / 3D 이해·툴 4, 유니티 우대 3 / 면접 10, 면접 두 번 5, 필요시 과제·테스트 3
#   인용 288078 "포트폴리오는 본인이 직접 작업한 작업물만 제출되어야 합니다", 287850 "제출 양식이나 분량에는 제한이 없습니다" — 원문 대조분. 회사 이름은 쓰지 않는다.
CA1 = f"""
{kick("게임 원화가 신입")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">원화 포폴,<br>몇 장이면<br>될까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 원화 공고 10건 중</p>
<div class="o" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">0건</div>
<p style="margin-top:14px">장수를 정해 준 공고예요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">몇 장 채워야 하나 세고 있었다면요.</p>
"""

CA2 = f"""
{kick("장수는 안 정했지만")}
<h1 style="font-size:88px"><span class="g">10건 모두</span><br>포트폴리오를<br>적었어요.</h1>
<div style="margin-top:22px">
{row("6건", "필수라고 못 박음", "없으면 지원이 안 돼요", "g")}
{row("4건", "제출 서류에 포함", "한 곳은 필요할 때만")}
</div>
<p class="body" style="margin-top:32px">한 공고는 양식도 분량도<br>제한이 없다고 적었어요.</p>
"""

CA3 = f"""
{kick("그림 말고 물어본 것")}
<h1 style="font-size:88px"><span class="b">3D</span>와 <span class="b">유니티</span>가<br>같이 나왔어요.</h1>
<div style="margin-top:22px">
{row("4건", "3D 이해나 3D 툴", "자격 2건 · 우대 2건")}
{row("3건", "유니티 경험", "모두 우대 사항")}
</div>
<p class="body" style="margin-top:32px">잘 그린 한 장에서 끝나지 않고<br><b>게임에 들어갈 그림</b>인지 본다고<br>저희는 읽었어요.</p>
"""

CA4 = f"""
{kick("서류 다음은")}
<h1 style="font-size:88px"><span class="o">절반</span>이 면접을<br>두 번 봐요.</h1>
<div style="margin-top:22px">
{row("5건", "1차와 2차 면접", "10건 모두 면접은 있었어요", "o")}
{row("3건", "필요하면 과제·테스트", "면접 뒤에 붙는 곳도 있어요")}
</div>
<p class="body" style="margin-top:32px">한 공고는 <b>본인이 직접 작업한 것만</b><br>내 달라고 적었어요.<br>어디까지 내가 했는지 말할 수 있어야 해요.</p>
"""

CA5 = f"""
{kick("저희라면 이렇게 채워요")}
<h1 style="font-size:88px">장수보다<br><span class="g">순서</span>부터 정해요.</h1>
{rows3([("01", "가고 싶은 공고 세 건 고르기"), ("02", "그 게임 그림체로 캐릭터 한 명"), ("03", "앞·옆·뒤와 장비까지 시트로"), ("04", "약한 그림은 빼고 다시 세기")])}
<p class="small" style="margin-top:26px">작은 표본이고 순서는 저희 의견이에요.</p>
"""

CA6 = f"""
<div class="kick mono">$ ./portfolio --pick-best</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>포폴 고를 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">그려 둔 그림을 가져오세요.<br>넣을 것과 뺄 것을 같이 골라요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# --- 49 게임 3D 모델러 신입 공고 14건 (12-23 티스토리 글 표본, 작은 표본·저희 의견) ---
#   3ds Max 10(다른 툴로 대신 가능 3), 텍스처 10, 게임 엔진 9(언리얼 6·유니티 2·이름 없이 1), 최적화 7 / 포트폴리오 언급 13(필수 9), 장수 지정 0
#   과제 절차에 있음 3·필요시 5, 면접 13(전형절차 빈 공고 1건 제외) / 만든 부분 밝히기 2. 회사 이름은 쓰지 않는다.
MD1 = f"""
{kick("게임 3D 모델러 신입")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">모델링만<br>잘하면<br>될까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 3D 모델러 공고 14건 중</p>
<div class="o" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">10건</div>
<p style="margin-top:14px">텍스처까지 적은 공고예요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">회색 모델만 쌓아 두고 있었다면요.</p>
"""

MD2 = f"""
{kick("툴은 이걸 가장 많이")}
<h1 style="font-size:88px"><span class="g">3ds Max</span>가<br>14건 중 10건.</h1>
<div style="margin-top:22px">
{row("10건", "3ds Max", "3건은 다른 툴로 대신해도 돼요", "g")}
{row("7건", "서브스턴스 페인터", "텍스처를 입히는 툴")}
{row("5건", "지브러쉬", "세밀한 형태를 깎는 툴")}
</div>
<p class="body" style="margin-top:32px">한 가지 툴을 끝까지 쓰는 게<br>먼저라고 저희는 봐요.</p>
"""

MD3 = f"""
{kick("모델링 다음에 물어본 것")}
<h1 style="font-size:88px"><span class="b">엔진</span>에 넣어<br>봤는지도 봐요.</h1>
<div style="margin-top:22px">
{row("9건", "게임 엔진", "언리얼 6 · 유니티 2 · 이름 없이 1")}
{row("7건", "최적화", "가볍게 돌아가는 모델")}
</div>
<p class="body" style="margin-top:32px">예쁜 렌더 한 장에서 멈추지 말고<br><b>게임 화면에 세워 둔 모습</b>까지<br>찍어 두면 좋아요.</p>
"""

MD4 = f"""
{kick("서류를 내고 나면")}
<h1 style="font-size:88px"><span class="o">과제</span>가 나올 수<br>있는 곳이 8건.</h1>
<div style="margin-top:22px">
{row("3건", "전형 절차에 과제", "처음부터 정해져 있어요", "o")}
{row("5건", "필요하면 과제 추가", "공고 아래 안내에 있어요")}
</div>
<p class="body" style="margin-top:32px">포트폴리오는 13건이 적었는데<br>장수를 정해 준 곳은 <b>0건</b>이었어요.</p>
"""

MD5 = f"""
{kick("저희라면 이렇게 채워요")}
<h1 style="font-size:88px">하나를<br><span class="g">끝까지</span> 가요.</h1>
{rows3([("01", "작은 소품 하나 모델링"), ("02", "텍스처까지 입히기"), ("03", "엔진에 올려 화면 찍기"), ("04", "내가 만든 부분 적어 두기")])}
<p class="small" style="margin-top:26px">작은 표본이고 순서는 저희 의견이에요.</p>
"""

MD6 = f"""
<div class="kick mono">$ ./model --texture --engine</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>모델 만들 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">만들다 만 모델도 가져오세요.<br>어디부터 이어 갈지 같이 정해요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# --- 50 게임 시스템 기획 신입 공고 8건 (12-24 티스토리 글 표본, 작은 표본·저희 의견) ---
#   플레이 경험·장르 이해 7(자격 5·우대 2), 문서 작성 6, 데이터 작업 6, 포트폴리오 6(필수 3), 엑셀·구글 시트 5, 엔진 4(모두 우대)
#   '역기획서' 0, 면접 두 번 7, 과제 가능 2, 사전 질문 2. 회사 이름은 쓰지 않는다.
SY1 = f"""
{kick("게임 시스템 기획 신입")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">기획자도<br>유니티부터<br>배울까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 시스템 기획 공고 8건 중</p>
<div class="o" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">0건</div>
<p style="margin-top:14px">엔진 경험을 자격에 적은 공고예요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">툴부터 고르고 있었다면요.</p>
"""

SY2 = f"""
{kick("엔진은 어디에 적혀 있었나")}
<h1 style="font-size:88px">4건 모두<br><span class="o">우대 사항</span>이에요.</h1>
<div style="margin-top:22px">
{row("2건", "유니티", "써 본 경험이 있으면 우대", "o")}
{row("2건", "언리얼", "써 본 경험이 있으면 우대")}
</div>
<p class="body" style="margin-top:32px">있으면 좋지만<br><b>먼저 갖출 조건</b>은 아니었어요.</p>
"""

SY3 = f"""
{kick("그 대신 많이 적은 것")}
<h1 style="font-size:88px"><span class="g">문서</span>와 <span class="g">표</span>로<br>정리하는 사람.</h1>
<div style="margin-top:22px">
{row("7건", "게임을 해 본 경험", "장르 이해까지 · 2건은 우대", "g")}
{row("6건", "문서 작성", "모두 자격이나 필요 소양")}
{row("6건", "데이터 작업", "테이블 설계, 데이터 입력")}
{row("5건", "엑셀·구글 시트", "1건은 우대")}
</div>
"""

SY4 = f"""
{kick("포트폴리오와 면접")}
<h1 style="font-size:88px">면접을 <span class="b">두 번</span><br>보는 곳이 7건.</h1>
<div style="margin-top:22px">
{row("6건", "포트폴리오", "3건은 필수로 표시했어요", "b")}
{row("2건", "과제가 더해질 수 있음", "면접 앞뒤로 필요할 때")}
</div>
<p class="body" style="margin-top:32px">'역기획서'라는 말을 쓴 공고는<br><b>한 건도 없었어요.</b></p>
"""

SY5 = f"""
{kick("저희라면 이렇게 시작해요")}
<h1 style="font-size:88px">시스템 <span class="g">하나</span>만<br>끝까지 써요.</h1>
{rows3([("01", "좋아하는 게임의 강화·상점 고르기"), ("02", "규칙을 글로 풀어 쓰기"), ("03", "단계별 값을 표에 넣기"), ("04", "빠진 규칙 찾아 고치기")])}
<p class="small" style="margin-top:26px">작은 표본이고 순서는 저희 의견이에요.</p>
"""

SY6 = f"""
<div class="kick mono">$ ./design --rule --table</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>기획서 쓸 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">공략 글이나 메모도 가져오세요.<br>기획서로 바꾸는 법을 같이 봐요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# 51 — 2026-12-26 고졸-게임회사-취업(티스토리)의 집계. 목록 201건의 학력 칸은 메인이 원본에서 다시 셈.
#   학력무관 198 / 초대졸 이상 2(기획) / 4년제 대졸 이상 1(원화·일러스트). 본문을 읽은 것은 16건.
HS1 = f"""
{kick("고졸 게임회사 취업")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">고졸이면<br>지원도<br>못 할까요?</h1>
<div class="win"><p class="lab mono">신입·경력 무관 게임 개발 공고 201건 중</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">198건</div>
<p style="margin-top:14px">학력 칸이 '학력무관'이었어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">그런데 이 칸만 믿으면 안 돼요.</p>
"""

HS2 = f"""
{kick("나머지 3건은 어디였나")}
<h1 style="font-size:88px">학력 조건은<br><span class="g">3건</span>뿐이에요.</h1>
<div style="margin-top:22px">
{row("2건", "기획", "초대졸 이상", "g")}
{row("1건", "원화·일러스트", "4년제 대졸 이상")}
{row("0건", "3D 모델링 · 프로그래밍", "두 직무 합쳐 66건 중")}
</div>
<p class="body" style="margin-top:32px">그래도 <b>낼 수 있다</b>는 뜻이지<br>뽑힌다는 뜻은 아니에요.</p>
"""

HS3 = f"""
{kick("칸과 본문이 다를 때")}
<h1 style="font-size:88px">'무관'인데<br><span class="o">석사 이상</span>도 있어요.</h1>
<div style="margin-top:22px">
{row("1건", "석사 이상을 자격에 적음", "전문연구요원을 뽑는 자리", "o")}
{row("3건", "급여 기준에 학력이 나옴", "같은 회사 공고예요")}
{row("1건", "면접 때 학교 서류", "고교 생활기록부를 받아요")}
</div>
<p class="body" style="margin-top:32px">학력무관 공고 <b>13건</b>의 본문을<br>읽어 본 결과예요.</p>
"""

HS4 = f"""
{kick("학력 대신 적혀 있던 것")}
<h1 style="font-size:88px">16건 중 14건이<br><span class="b">포트폴리오</span>예요.</h1>
<div style="margin-top:22px">
{row("14건", "포트폴리오", "6건은 필수로 표시했어요", "b")}
{row("9건", "툴·언어 이름", "자격에 적힌 것만 셌어요")}
{row("6건", "과제나 테스트", "4건은 필요할 때만")}
{row("5건", "병역을 마쳤거나 면제", "남자 지원자 조건")}
</div>
"""

HS5 = f"""
{kick("저희라면 이렇게 시작해요")}
<h1 style="font-size:88px">공고 <span class="g">다섯 건</span>부터<br>읽어 봐요.</h1>
{rows3([("01", "학력 칸과 본문 자격 따로 적기"), ("02", "병역 문장 확인하기"), ("03", "해 보고 싶은 직무 하나 고르기"), ("04", "작업물 하나 끝까지 만들기")])}
<p class="small" style="margin-top:26px">12월 26일 채용 사이트 한 곳 기준이고 순서는 저희 의견이에요.</p>
"""

HS6 = f"""
<div class="kick mono">$ ./apply --check</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>공고 볼 때<br><span class="g">꺼내 보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">진학할지 바로 준비할지 고민된다면<br>부모님과 함께 오셔도 좋아요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# 52 — 2026-12-28 게임회사-취업-나이(티스토리)의 집계. 메인이 저장된 공고 원본에서 나이 표기를 다시 검색함.
#   나이 상한·하한 0/197, '연령 제한없음' 3건(한 회사) / 신입 34건·정규직 포함 10건·포트폴리오 31건
#   한국콘텐츠진흥원 「2026 게임종사자 노동환경 조사」 31쪽 연령대 / 고령자고용법 제4조의4
AG1 = f"""
{kick("게임회사 취업 나이")}
<h1 style="font-size:132px;letter-spacing:-6.5px;line-height:1.08;margin-left:-5px">서른이면<br>너무<br>늦었을까요?</h1>
<div class="win"><p class="lab mono">나이 제한을 적은 신입·경력 무관 공고</p>
<div class="g" style="margin-top:12px;font-size:170px;line-height:1.02;font-weight:800;letter-spacing:-8px;white-space:nowrap">0건</div>
<p style="margin-top:14px">게임 개발 공고 197건을 살펴봤어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">먼저 걸리는 건 따로 있었어요.</p>
"""

AG2 = f"""
{kick("나이 조건을 찾아보니")}
<h1 style="font-size:88px">나이로 가르면<br><span class="g">안 되는 법</span>이 있어요.</h1>
<div style="margin-top:22px">
{row("0건", "나이 상한이나 하한", "197건 중", "g")}
{row("3건", "'연령 제한없음'이라고 적음", "모두 같은 회사예요")}
{row("법", "모집·채용의 나이 차별 금지", "합리적인 이유가 있으면 예외")}
</div>
<p class="body" style="margin-top:32px">그래도 <b>낼 수 있다</b>는 뜻이지<br>나이를 전혀 안 본다는 약속은 아니에요.</p>
"""

AG3 = f"""
{kick("지금 일하는 사람들의 나이")}
<h1 style="font-size:88px">절반 가까이가<br><span class="b">30대</span>예요.</h1>
<div style="margin-top:22px">
{row("49.4%", "30대", "3,000명 중 1,483명", "b")}
{row("30.3%", "40대", "909명")}
{row("10.8%", "20대", "325명")}
{row("9.4%", "50대 이상", "283명")}
</div>
<p class="small" style="margin-top:26px">한국콘텐츠진흥원 2026 게임종사자 노동환경 조사.<br>처음 들어간 나이가 아니라 지금 나이예요.</p>
"""

AG4 = f"""
{kick("나이보다 먼저 걸리는 것")}
<h1 style="font-size:88px">'신입' 공고는<br><span class="o">34건</span>뿐이에요.</h1>
<div style="margin-top:22px">
{row("427건", "경력 연차를 요구", "전체 공고 715건 중", "o")}
{row("34건", "경력 칸이 '신입'", "기획·원화·3D·프로그래밍")}
{row("10건", "그중 정규직 포함", "나머지는 계약직·인턴이 많아요")}
{row("31건", "그중 포트폴리오를 적음", "34건 중")}
</div>
"""

AG5 = f"""
{kick("저희라면 이렇게 시작해요")}
<h1 style="font-size:88px">직장은 <span class="g">그대로</span> 두고<br>하나만 끝내 봐요.</h1>
{rows3([("01", "한 주에 쓸 요일 먼저 정하기"), ("02", "직무 하나 골라 맛보기"), ("03", "석 달 안에 작은 작업물 하나 끝내기"), ("04", "계속하고 싶은지 보고 다음 정하기")])}
<p class="small" style="margin-top:26px">12월 28일 채용 사이트 한 곳 기준이고 순서는 저희 의견이에요.</p>
"""

AG6 = f"""
<div class="kick mono">$ ./start --age any</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">고민하는<br>친구에게<br><span class="g">보내 주세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">지금 하는 일과 쓸 수 있는 시간만<br>알려 주셔도 상담할 수 있어요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

# 53: 게임과 합격생이 면접에서 받은 질문. 본사 유튜브 합격 인터뷰 5편의 화면 자막(posts 12-15·12-20·12-21·12-28 작업보고서의 발언 확인 표).
IQ1 = f"""
{kick("게임과 합격생이 면접에서 들은 말")}
<h1 style="font-size:150px;letter-spacing:-7px;line-height:1.06;margin-left:-6px">"저를<br><span class="o">설득해</span><br>보세요"</h1>
<div class="win" style="margin-top:44px"><p class="lab mono">시스템 기획서를 낸 합격생에게</p>
<p style="margin-top:16px;font-size:52px;line-height:1.35;font-weight:700;color:#fff">이 시스템을 왜 만들어야 하는지<br>저를 설득해 보세요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">합격생 다섯 명이 받은 질문을 모았어요.</p>
"""

IQ2 = f"""
{kick("기획으로 지원했다면")}
<h1 style="font-size:88px">질문은 내가 낸<br><span class="g">기획서</span>에서 나왔어요.</h1>
<div style="margin-top:22px">
{row("시스템", "이 시스템을 왜 만들어야 하나", "시스템 기획서를 낸 분", "g")}
{row("콘텐츠", "이 콘텐츠를 왜 만들어야 하나", "콘텐츠 기획서도 같은 질문")}
{row("참고작", "기획서의 바탕이 된 게임", "좋아하던 게임으로 기획서를 쓴 분")}
</div>
<p class="body" style="margin-top:32px">재미있어서 넣었다는 말만으로는<br><b>설득이 되기 어려워요.</b></p>
"""

IQ3 = f"""
{kick("QA로 지원했다면")}
<h1 style="font-size:88px"><span class="b">좋은 게임</span>이<br>뭐냐고 물었어요.</h1>
<div style="margin-top:22px">
{row("질문 1", "좋은 게임은 무엇인가", "", "b")}
{row("답", "새 유저가 계속 들어오고", "기존 유저도 꾸준히 남는 게임")}
{row("질문 2", "왜 이 게임을 분석했나", "", "b")}
{row("답", "잘 아는 게임이어야", "섬세하게 분석하고 개선점을 낼 수 있어서")}
</div>
"""

IQ4 = f"""
{kick("프로그래밍으로 지원했다면")}
<h1 style="font-size:88px">전공 질문만<br><span class="o">3개</span> 받은 분도 있어요.</h1>
<div style="margin-top:22px">
{row("처음", "자기소개와 지원 동기")}
{row("전공", "개인적인 전공 질문 3개", "", "o")}
{row("예시", "리스트와 배열의 차이점과 장점", "다른 합격생이 받은 전공 질문")}
{row("끝", "마지막으로 하고 싶은 말")}
</div>
"""

IQ5 = f"""
{kick("저희라면 이렇게 연습해요")}
<h1 style="font-size:88px">내 작품에<br><span class="g">왜</span>를 세 번 물어요.</h1>
{rows3([("01", "왜 이걸 만들었나"), ("02", "왜 이 방법을 골랐나"), ("03", "왜 다른 방법은 안 썼나"), ("04", "답을 소리 내어 1분 말해 보기")])}
<p class="small" style="margin-top:26px">본사 유튜브의 합격생 인터뷰 다섯 편에서 옮겼어요.<br>질문은 학교마다, 해마다 달라지고 연습 순서는 저희 의견이에요.</p>
"""

IQ6 = f"""
<div class="kick mono">$ ./interview --why</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">저장해 두고<br>친구와 서로<br><span class="g">물어보세요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">만들던 작품이나 기획서를 가져오세요.<br>말로 설명이 안 되는 곳부터 같이 찾아요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

NY1 = f"""
{kick("새해 목표에 이렇게 적었다면")}
<h1 style="font-size:150px;letter-spacing:-7px;line-height:1.06;margin-left:-6px">'게임회사<br>취업하기'<br><span class="o">다시 써요</span></h1>
<div class="win" style="margin-top:44px"><p class="lab mono">이 목표에 빠진 것</p>
<p style="margin-top:16px;font-size:52px;line-height:1.35;font-weight:700;color:#fff">오늘 뭘 만들지가<br>안 적혀 있어요.</p></div>
<p class="body" style="margin-top:34px;color:{SUB}">신입 공고가 달라는 것에 맞춰 고쳐 봤어요.</p>
"""

NY2 = f"""
{kick("원화를 준비한다면")}
<h1 style="font-size:88px">그림 수 말고<br><span class="g">캐릭터 한 명</span>.</h1>
<div class="win" style="margin-top:30px"><p class="lab mono">작년 목표</p><p style="margin-top:8px;font-size:42px;color:#8A93AD;text-decoration:line-through;text-decoration-thickness:4px">포트폴리오 만들기</p>
<p class="lab mono g" style="margin-top:24px">올해 목표</p><p style="margin-top:8px;font-size:48px;line-height:1.35;font-weight:700;color:#fff">캐릭터 한 명을<br>앞·옆·뒤 시트까지 그리기</p></div>
<div style="margin-top:18px">
{row("10건", "모두 포트폴리오를 언급", "원화 공고 10건 중", "g")}
{row("0건", "장수를 정해 준 곳")}
</div>
<p class="small" style="margin-top:24px">채용 사이트 한 곳에서 12월에 모은 신입·경력 무관 공고예요.<br>작은 표본이고 목표는 저희 의견이에요.</p>
"""

NY3 = f"""
{kick("3D를 준비한다면")}
<h1 style="font-size:88px">소품 하나를<br><span class="g">게임 화면</span>까지.</h1>
<div class="win" style="margin-top:30px"><p class="lab mono">작년 목표</p><p style="margin-top:8px;font-size:42px;color:#8A93AD;text-decoration:line-through;text-decoration-thickness:4px">3ds Max 배우기</p>
<p class="lab mono g" style="margin-top:24px">올해 목표</p><p style="margin-top:8px;font-size:48px;line-height:1.35;font-weight:700;color:#fff">소품 하나에 텍스처 입혀<br>엔진에 세워 두기</p></div>
<div style="margin-top:18px">
{row("10건", "텍스처", "3D 모델러 공고 14건 중", "g")}
{row("9건", "게임 엔진")}
</div>
<p class="small" style="margin-top:24px">채용 사이트 한 곳에서 12월에 모은 신입·경력 무관 공고예요.<br>작은 표본이고 목표는 저희 의견이에요.</p>
"""

NY4 = f"""
{kick("프로그래밍을 준비한다면")}
<h1 style="font-size:88px">강의 완강 말고<br><span class="g">게임 완성</span>.</h1>
<div class="win" style="margin-top:30px"><p class="lab mono">작년 목표</p><p style="margin-top:8px;font-size:42px;color:#8A93AD;text-decoration:line-through;text-decoration-thickness:4px">유니티 강의 다 듣기</p>
<p class="lab mono g" style="margin-top:24px">올해 목표</p><p style="margin-top:8px;font-size:48px;line-height:1.35;font-weight:700;color:#fff">작은 게임을 끝 화면까지 만들어<br>GitHub에 올리기</p></div>
<div style="margin-top:18px">
{row("6건", "코드·GitHub", "유니티 개발 공고 8건 중", "g")}
{row("4건", "직접 짠 부분 밝히기")}
</div>
<p class="small" style="margin-top:24px">채용 사이트 한 곳에서 12월에 모은 신입·경력 무관 공고예요.<br>작은 표본이고 목표는 저희 의견이에요.</p>
"""

NY5 = f"""
{kick("기획을 준비한다면")}
<h1 style="font-size:88px">아이디어 말고<br><span class="g">규칙과 표</span>.</h1>
<div class="win" style="margin-top:30px"><p class="lab mono">작년 목표</p><p style="margin-top:8px;font-size:42px;color:#8A93AD;text-decoration:line-through;text-decoration-thickness:4px">재밌는 아이디어 모으기</p>
<p class="lab mono g" style="margin-top:24px">올해 목표</p><p style="margin-top:8px;font-size:48px;line-height:1.35;font-weight:700;color:#fff">좋아하는 게임의 강화 하나를<br>규칙과 표로 써 보기</p></div>
<div style="margin-top:18px">
{row("6건", "문서 작성", "시스템 기획 공고 8건 중", "g")}
{row("5건", "엑셀·구글 시트")}
</div>
<p class="small" style="margin-top:24px">채용 사이트 한 곳에서 12월에 모은 신입·경력 무관 공고예요.<br>작은 표본이고 목표는 저희 의견이에요.</p>
"""

NY6 = f"""
<div class="kick mono">$ ./newyear --goal</div>
<h1 style="font-size:120px;letter-spacing:-5.5px;line-height:1.1;margin-top:30px">올해 목표,<br>한 줄만<br><span class="g">고쳐 봐요.</span></h1>
<p class="body" style="margin-top:44px;color:{SUB}">저장해 두고 분야에 맞는 장을 꺼내 보세요.<br>분야를 못 정했다면 상담에서 같이 정해요.</p>
<div class="cta">프로필 링크에서 상담 신청</div>
<p class="mono g" style="margin-top:34px;font-size:60px;font-weight:700;letter-spacing:1px">042-716-7439</p>
<p class="small" style="margin-top:10px;font-size:30px">SBS아카데미게임학원 대전점 · 둔산동</p>
"""

SETS = {"39": [WX1, WX2, WX3, WX4, WX5, WX6], "40": [IV1, IV2, IV3, IV4, IV5, IV6], "41": [PF1, PF2, PF3, PF4, PF5, PF6],
        "42": [QA1, QA2, QA3, QA4, QA5, QA6], "43": [AI1, AI2, AI3, AI4, AI5, AI6],
        "44": [SC1, SC2, SC3, SC4, SC5, SC6], "45": [LV1, LV2, LV3, LV4, LV5, LV6],
        "46": [UN1, UN2, UN3, UN4, UN5, UN6], "47": [UR1, UR2, UR3, UR4, UR5, UR6], "48": [CA1, CA2, CA3, CA4, CA5, CA6],
        "49": [MD1, MD2, MD3, MD4, MD5, MD6], "50": [SY1, SY2, SY3, SY4, SY5, SY6],
        "51": [HS1, HS2, HS3, HS4, HS5, HS6],
        "52": [AG1, AG2, AG3, AG4, AG5, AG6],
        "53": [IQ1, IQ2, IQ3, IQ4, IQ5, IQ6],
        "54": [NY1, NY2, NY3, NY4, NY5, NY6]}

if __name__ == "__main__":
    n = 0
    for key, slides in SETS.items():
        for i, body in enumerate(slides, start=1):
            (SRC / f"v2_{key}_{i:02d}.html").write_text(frame(i, body, len(slides)), encoding="utf-8")
            n += 1
    print("written", n)
