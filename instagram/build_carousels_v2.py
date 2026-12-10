"""카드뉴스 v2 — .claude/skills/frontend-design/적용규칙.md 를 적용한 버전 (2026-10-28).

사용: python3 instagram/build_carousels_v2.py && node .claude/skills/aeo-blog/scripts/render.mjs instagram/assets
파일: instagram/assets/v2_02_01.png ~ v2_02_06.png (6장, 2026-10-29 개정), v2_03_01.png ~ v2_03_07.png (7장), v2_04_01.png ~ v2_04_06.png (6장), v2_05_01.png ~ v2_05_06.png (6장), v2_06_01.png ~ v2_06_06.png (6장, 2026-11-01), v2_07_01.png ~ v2_07_06.png (6장, 2026-11-02), v2_08_01.png ~ v2_08_06.png (6장, 2026-11-03), v2_09_01.png ~ v2_09_06.png (6장, 2026-11-04), v2_10_01.png ~ v2_10_06.png (6장, 2026-11-05), v2_11_01.png ~ v2_11_06.png (6장, 2026-11-06), v2_12_01.png ~ v2_12_06.png (6장, 2026-11-07), v2_13_01.png ~ v2_13_06.png (6장, 2026-11-09), v2_14_01.png ~ v2_14_06.png (6장, 2026-11-09), v2_15_01.png ~ v2_15_06.png (6장, 2026-11-11), v2_16_01.png ~ v2_16_06.png (6장, 2026-11-12)
       특정 묶음만 렌더링: node .claude/skills/aeo-blog/scripts/render.mjs instagram/assets v2_03_

디자인 계획(02 성적이 낮아도 게임학과):
- 바탕 종이(#F4F6FB) + 네이비 잉크. 오렌지는 장마다 한 곳.
- 기억 요소 = 거대한 숫자 '5'와 등급 위치 눈금. 카드 상자 없음. 번호는 실제 순서(서류→면접)에만.
- 수치·사실은 posts/2026-10-01_게임학과-내신-5등급 (ZDNet 2026.09.09 등) 에서만.

디자인 계획(03 국비로 배우는 게임·웹툰, 2026-10-28 로컬 세션):
- 같은 종이 바탕·네이비 잉크. 02와 짝을 이루도록 표지의 기억 요소 = 거대한 숫자 '300만원'(5년 한도).
- 상자 없음. 번호는 실제 순서(신청 5단계)에만. 오렌지는 장마다 한 곳(가장 중요한 한 줄).
- 수치·사실은 posts/2026-10-19_대전-국비지원-교육 (고용24 국민내일배움카드 제도 안내, 2026.10.19 확인)과
  brand/profile.md(대전점 고용24 등록 과정 3개, 입과 전 상담+간단한 실기)에서만. 훈련비·자부담 금액은 쓰지 않는다.

디자인 계획(04 게임학과, 이름은 수십 개·갈래는 셋, 2026-10-30 로컬 세션):
- 같은 종이 바탕·네이비 잉크. 표지의 기억 요소 = 거대한 숫자 '3'(갈래 셋). 상자 없음. 번호는 실제 순서(고르는 3단계)에만.
- 수치·사실은 posts/2026-10-03_게임학과-종류 (홍익대 세종 게임학부 전공 계열, 공주대 게임디자인학과, 목원대 두 학과·실기 90%,
  청강대 게임콘텐츠스쿨 면접전형 88명 — ZDNet 2026.09.09) 에서만. 문구는 humanize-korean 윤문본.
"""
from build_assets import SRC, page

NAVY, ORANGE, PAPER, MIST = "#1E2A78", "#FF5A36", "#F4F6FB", "#7A82B4"

CSS = f"""
.canvas{{background:{PAPER};color:{NAVY}}}
.in{{position:absolute;left:96px;right:96px;top:96px;bottom:96px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:baseline;font-size:30px;font-weight:600;color:{MIST}}}
.top b{{color:{NAVY};font-weight:700}}
.foot{{margin-top:auto;display:flex;align-items:center;justify-content:space-between}}
.foot img{{height:34px;display:block}}
.foot span{{font-size:28px;color:{MIST};font-weight:600}}
.lead{{font-size:40px;line-height:1.45;font-weight:600;letter-spacing:-.8px}}
.body{{font-size:36px;line-height:1.5;font-weight:500;letter-spacing:-.6px;color:{NAVY}}}
.body p+p{{margin-top:22px}}
.small{{font-size:27px;line-height:1.5;color:{MIST};font-weight:500}}
h1{{font-weight:800;letter-spacing:-3px;line-height:1.08}}
.mark{{color:{ORANGE}}}
"""


# 2026-11-27 후킹 규칙(적용규칙.md '멈추게 하는 표지'): 장 본문이 DARK 표식으로 시작하면 네이비 바탕 + 흰 로고로 그린다.
# 표지와 마지막 장(저장·상담 유도)에만 쓴다. 표식이 없는 장은 예전과 똑같은 HTML이 나온다.
DARK = "<!--dark-->"
W70 = "rgba(255,255,255,.7)"
DARK_CSS = f"""
.dk{{position:absolute;inset:0;background:{NAVY};color:#fff}}
.dk .top{{color:{W70}}}
.dk .top b{{color:#fff}}
.dk .foot span{{color:{W70}}}
.dk .body{{color:#fff}}
.dk .small{{color:{W70}}}
"""


def frame(n, body, chip="입시", series="성적이 낮아도 게임학과", total=7):
    dark = body.lstrip().startswith(DARK)
    top = f'<div class="top"><span><b>{chip}</b>&nbsp; {series}</span><span>{n}/{total}</span></div>' if n > 1 else ""
    tail = "대전점" if n < total else "@sbs_game_daejeon"
    if dark and n == 1:
        tail = "옆으로 넘겨 보세요"
    foot = f'<div class="foot"><img src="logo/SBS아카데미게임학원_{"White" if dark else "Color"}.png" alt="SBS아카데미게임학원"><span>{tail}</span></div>'
    inner = f'<div class="in">{top}{body}{foot}</div>'
    if dark:
        return page(1080, 1350, f'<div class="dk">{inner}</div>', CSS + DARK_CSS)
    return page(1080, 1350, inner, CSS)


# ───────────────────────── 02 성적 0%, 포트폴리오 100% (2026-10-29 개정, 6장) ─────────────────────────
# 목표는 상담 유입. 청강대를 앞세워 "내신을 안 보는 전형"을 알리고, 내 성적으로 되는지는 상담에서 보게 한다.
# 문구는 humanize-korean 윤문본 그대로. 수치: ZDNet 2026.09.09(청강대 88·50명), 계원예대 2026 요강(면접 100%),
# 전문대학 2027 수시 2차 접수 11.11~25. 오렌지는 장마다 한 곳.

def pct(label, num, hot=False, size=300):
    col = ORANGE if hot else NAVY
    return f"""
<div style="margin-top:26px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">{label}</div>
<div style="font-size:{size}px;line-height:.9;font-weight:800;letter-spacing:-16px;margin-left:-10px;color:{col}">{num}<span style="font-size:{size//2}px;letter-spacing:-3px;margin-left:8px">%</span></div>"""

# 1 표지 — 0%와 100%, 숫자 둘이 전부
S1 = f"""
{pct("성적", "0")}
{pct("포트폴리오", "100", True)}
<h1 style="margin-top:64px;font-size:66px;letter-spacing:-2px">청강대 게임과부터 미대까지,<br>내신 없이 들어가는 전형이 있어요.</h1>
"""

# 2 청강대 면접전형 — 100%와 모집 인원
S2 = f"""
<h1 style="margin-top:44px;font-size:84px">청강대는 면접전형으로<br>제일 많이 뽑아요.</h1>
<p class="small" style="margin-top:22px">게임콘텐츠스쿨 면접전형</p>
<div style="margin-top:10px;display:flex;align-items:flex-end;gap:28px">
  <div style="font-size:210px;line-height:.85;font-weight:800;letter-spacing:-10px;color:{NAVY}">100<span style="font-size:100px;letter-spacing:-2px">%</span></div>
  <p class="body" style="padding-bottom:12px">면접</p>
</div>
<p class="body" style="margin-top:28px">포트폴리오로 평가해요. <b style="color:{ORANGE}">내신은 안 봐요.</b></p>
<div style="margin-top:44px;display:flex;gap:72px">
  <div><div style="font-size:120px;line-height:.9;font-weight:800;letter-spacing:-5px">88<span style="font-size:48px;letter-spacing:-1px;margin-left:6px">명</span></div><p class="small" style="margin-top:10px">수시 1차</p></div>
  <div><div style="font-size:120px;line-height:.9;font-weight:800;letter-spacing:-5px">50<span style="font-size:48px;letter-spacing:-1px;margin-left:6px">명</span></div><p class="small" style="margin-top:10px">수시 2차</p></div>
</div>
<p class="body" style="margin-top:40px">애니메이션 스쿨, 웹툰 스쿨도<br>면접전형은 똑같아요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: ZDNet Korea 2026.09.09, 청강대 2027학년도 모집요강</p>
"""

# 3 청강대 말고도
S3 = f"""
<h1 style="margin-top:48px;font-size:88px">청강대 말고도<br>그런 데가 있어요.</h1>
<div class="body" style="margin-top:64px;line-height:1.6">
<p>계원예대 게임미디어과도<br><span style="font-size:64px;font-weight:800;letter-spacing:-2px">면접 100%</span>예요.</p>
<p style="margin-top:40px">미대 쪽에도 손그림 실기 없이<br>포트폴리오랑 면접으로 뽑는 전형이 있어요.</p>
</div>
<p class="lead" style="margin-top:72px">그림으로 대학 가는 길이<br><u style="text-decoration-color:{ORANGE};text-decoration-thickness:8px;text-underline-offset:12px">실기 하나만은 아니거든요.</u></p>
"""

# 4 내 성적으로 되나요?
S4 = f"""
<h1 style="margin-top:48px;font-size:72px;letter-spacing:-2px">그럼 다들 물어요.</h1>
<h1 style="margin-top:14px;font-size:100px">“내 성적으로<br>되나요?”</h1>
<div class="body" style="margin-top:56px;line-height:1.6">
<p>내 성적에 따라 위치가 다르게 보여요.</p>
<p>대학마다 비교과 요건이 따로 있고<br>게임·웹툰·애니·디자인은 내는 포트폴리오가 다 달라요.</p>
</div>
<p class="lead" style="margin-top:auto;padding-bottom:40px">성적표랑 학생부 들고 오시면<br><b style="color:{ORANGE}">전형별로 같이 봐 드려요.</b></p>
"""

# 5 수시 2차 일정 — 학년은 큰 글자, 번호 없음
def grade(g, text, hot=False):
    return f"""
<div style="display:flex;gap:30px;align-items:flex-start;margin-top:44px">
<div style="flex:none;width:250px;font-size:84px;font-weight:800;letter-spacing:-4px;line-height:1;color:{ORANGE if hot else NAVY}">{g}</div>
<p class="body" style="padding-top:12px">{text}</p></div>"""

S5 = f"""
<h1 style="margin-top:48px;font-size:84px">수시 2차 원서접수</h1>
<div style="margin-top:30px;font-size:118px;line-height:1;font-weight:800;letter-spacing:-5px;color:{ORANGE}">11월 11일 ~ 25일</div>
{grade("고3", "지금 있는 작품으로 어디까지 되는지<br>바로 확인해야 하고요.")}
{grade("고1·고2", "겨울방학 전에 포트폴리오<br>방향부터 잡아야 해요.")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 전문대학 2027학년도 수시 2차 일정 안내</p>
"""

# 6 상담 — 버튼 흉내 대신 문장으로
S6 = f"""
<h1 style="margin-top:60px;font-size:92px">내 성적으로<br>어느 전형까지 되는지</h1>
<p class="lead" style="margin-top:44px">성적표 한 장 들고 오세요.<br>게임·웹툰·애니·디자인, 그림으로 가는 학과라면<br>전형별 가능성이랑 준비 순서를 정리해 드려요.</p>
<div class="body" style="margin-top:72px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ───────────────────────── 03 국비로 배우는 게임·웹툰 ─────────────────────────
K_CHIP, K_SERIES = "취업·국비", "국비로 배우는 게임·웹툰"

# 1 표지 — 거대한 300만원 하나가 전부 (02의 '5등급'과 짝)
K1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">내일배움카드, 5년간</div>
<div style="margin-top:20px;display:flex;align-items:baseline;color:{NAVY};white-space:nowrap">
  <span style="font-size:350px;line-height:.86;font-weight:800;letter-spacing:-20px;margin-left:-12px">300</span>
  <span style="font-size:124px;font-weight:800;letter-spacing:-4px;margin-left:10px">만원</span>
</div>
<h1 style="margin-top:110px;font-size:84px">국비로 게임·웹툰,<br>배울 수 있어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">상담부터 카드 신청까지<br>7장으로 정리했어요.</p>
"""

# 2 결론 — 순서는 상담 먼저 (brand/profile.md 2026-10-28: 입과 테스트가 있어 카드부터 만들면 입과가 안 될 수 있음)
K2 = f"""
<h1 style="margin-top:60px;font-size:112px">상담 먼저,<br>카드는 그다음.</h1>
<p class="lead" style="margin-top:48px">학원 상담에서 <u style="text-decoration-color:{ORANGE};text-decoration-thickness:8px;text-underline-offset:12px">과정과 입과 절차</u>를 확인한 뒤<br>내일배움카드를 신청하는 순서를 권해요.</p>
<div class="body" style="margin-top:72px">
<p>카드부터 만들면 과정에 따라<br>입과가 안 될 수 있어요.</p>
<p>한도는 통장에 들어오는 현금이 아니라<br>훈련비를 결제할 때 쓰는 금액이에요.</p>
</div>
"""

# 3 카드 한눈에 — 숫자를 왼쪽 큰 글자로, 상자 없이
def fact(num, unit, label, note, hot=False):
    col = ORANGE if hot else NAVY
    return f"""
<div style="display:flex;gap:34px;align-items:flex-start;margin-top:46px">
<div style="flex:none;width:300px;line-height:1;color:{col}"><span style="font-size:112px;font-weight:800;letter-spacing:-5px">{num}</span><span style="font-size:48px;font-weight:800;letter-spacing:-1px;margin-left:6px">{unit}</span></div>
<div style="padding-top:18px"><p class="body" style="font-weight:700">{label}</p><p class="small" style="margin-top:6px">{note}</p></div></div>"""

K3 = f"""
<h1 style="margin-top:48px;font-size:88px">내일배움카드,<br>숫자 세 개만 기억해요.</h1>
{fact("300", "만원", "지원 한도, 5년간", "요건을 채우면 1회 200만원 추가<br>(총 500만원 이내)")}
{fact("0~55", "%", "자부담", "정부승인 훈련비 기준.<br>직종·과정 유형에 따라 달라요", True)}
{fact("5", "년", "유효기간", "남은 한도는 기간이 지나면 사라져요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 고용24 「국민내일배움카드」 제도 안내 (2026.10.19 확인)<br>한도·자부담·절차는 바뀔 수 있어요. 고용24에서 최신 내용을 확인하세요.</p>
"""

# 4 신청 5단계 — 실제 순서이므로 번호 사용
def step(n, text, note="", hot=False):
    return f"""
<div style="display:flex;gap:30px;align-items:flex-start;margin-top:34px">
<div style="flex:none;width:92px;font-size:84px;font-weight:800;letter-spacing:-3px;line-height:1;color:{ORANGE if hot else NAVY}">{n}</div>
<div style="padding-top:16px"><p class="body" style="font-weight:700">{text}</p>{f'<p class="small" style="margin-top:4px">{note}</p>' if note else ''}</div></div>"""

K4 = f"""
<h1 style="margin-top:48px;font-size:88px">신청은<br>다섯 단계예요.</h1>
{step(1, "학원 상담·과정 확인", "대상 여부와 입과 절차(간단한 실기)를 먼저 확인해요", True)}
{step(2, "고용24 가입", "work24.go.kr")}
{step(3, "내일배움카드 신청")}
{step(4, "과정 검색·입과 절차", "지역 '대전' + 과정명")}
{step(5, "수강 신청·결제", "자부담이 있으면 함께 내요")}
"""

# 5 국가기간·전략산업직종훈련 — 핵심 한 줄만 오렌지 선으로
K5 = f"""
<h1 style="margin-top:48px;font-size:84px">'국가기간·전략산업<br>직종훈련'은 뭐가 달라요?</h1>
<div class="body" style="margin-top:56px;line-height:1.7">
<p>국가 경제에 중요한 기간산업이나<br>인력이 부족한 전략산업 분야 인재를<br>기르려고 정부가 지정한 훈련이에요.</p>
</div>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:64px;font-weight:800;letter-spacing:-2px;line-height:1.15">같은 카드로 들어요.</div>
<p class="body" style="margin-top:14px">다만 지원 조건과 자부담이<br>일반 과정과 다를 수 있어요.</p>
</div>
<p class="body" style="margin-top:52px">정확한 훈련비와 내 부담금은<br>고용24에서 과정명을 검색해 확인하세요.</p>
"""

# 6 대전점 등록 과정 3개 — 순서가 아니므로 번호 없음
def course(name, kind, hot=False):
    return f"""
<div style="margin-top:46px">
<div style="font-size:72px;font-weight:800;letter-spacing:-2.5px;line-height:1.1;color:{ORANGE if hot else NAVY}">{name}</div>
<p class="small" style="margin-top:10px;font-size:30px">{kind}</p></div>"""

K6 = f"""
<h1 style="margin-top:48px;font-size:88px">고용24에 있는<br>대전점 과정, 셋.</h1>
{course("게임그래픽", "국민내일배움카드 과정")}
{course("게임프로그래밍(유니티)", "국가기간·전략산업직종훈련", True)}
{course("웹툰", "국민내일배움카드 과정")}
<p class="body" style="margin-top:auto;padding-bottom:40px">세 과정 모두 입과 전에<br>상담과 간단한 실기로 기초를 확인해요.</p>
"""

# 7 상담
K7 = f"""
<h1 style="margin-top:60px;font-size:92px">내가 대상인지,<br>자부담은 얼마인지</h1>
<p class="lead" style="margin-top:44px">과정별 대상 여부와 입과 절차를<br>상담에서 정리해 드려요. 카드 신청은 그다음에.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ───────────────────────── 04 게임학과, 이름은 수십 개·갈래는 셋 (2026-10-30, 6장) ─────────────────────────
G_CHIP, G_SERIES = "입시", "게임학과, 갈래는 셋"

# 1 표지 — 거대한 '3' 하나
G1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임학과 이름은 수십 개, 갈래는</div>
<div style="margin-top:8px;display:flex;align-items:baseline;color:{NAVY};white-space:nowrap">
  <span style="font-size:420px;line-height:.86;font-weight:800;letter-spacing:-20px;margin-left:-14px">3</span>
  <span style="font-size:124px;font-weight:800;letter-spacing:-4px;margin-left:14px">갈래</span>
</div>
<h1 style="margin-top:96px;font-size:84px">이름만 보고 원서 쓰면<br><span class="mark">엉뚱한 과</span>에 가요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">게임디자인학과인데 그림을 안 배우기도 해요.</p>
"""

# 2 세 갈래 — 순서가 아니므로 번호 없음
def track(name, learn, job, hot=False):
    return f"""
<div style="margin-top:44px">
<div style="font-size:72px;font-weight:800;letter-spacing:-2.5px;line-height:1.1;color:{ORANGE if hot else NAVY}">{name}</div>
<p class="body" style="margin-top:12px">{learn}</p>
<p class="small" style="margin-top:6px">{job}</p></div>"""

G2 = f"""
<h1 style="margin-top:48px;font-size:88px">세 갈래,<br>배우는 게 달라요.</h1>
{track("공학계", "C++·C#, 언리얼·유니티 같은 엔진", "프로그래머로 이어져요")}
{track("미술계", "드로잉·원화, 3D 모델링, UI", "원화가·3D 아티스트로 이어져요", True)}
{track("콘텐츠·융합", "게임 기획·시나리오에<br>그래픽·프로그래밍 기초를 얹어요", "기획자·레벨 디자이너로 이어져요")}
"""

# 3 같은 이름, 다른 과
def school(name, text):
    return f"""
<div style="margin-top:40px;padding-left:28px;border-left:6px solid rgba(30,42,120,.18)">
<div style="font-size:44px;font-weight:800;letter-spacing:-1.5px;line-height:1.2">{name}</div>
<p class="body" style="margin-top:10px">{text}</p></div>"""

G3 = f"""
<h1 style="margin-top:48px;font-size:88px">같은 이름인데<br>다른 과예요.</h1>
{school("홍익대(세종) 게임학부", "한 학부 안에서 게임소프트웨어전공은 공학계,<br>게임그래픽디자인전공은 미술계로 따로 뽑아요.")}
{school("공주대 게임디자인학과", "이름에 '디자인'이 있지만<br>기획·그래픽·프로그래밍을 같이 배워요.")}
{school("목원대", "코드 중심의 게임소프트웨어공학과와<br>그림 실기로 뽑는 게임콘텐츠학과가 따로 있어요.")}
<p class="lead" style="margin-top:auto;padding-bottom:40px">원서 전에 모집요강의 <b style="color:{ORANGE}">계열 표기</b>와<br>학과 교과목을 꼭 같이 봐야 해요.</p>
"""

# 4 갈래 따라 입시가 달라요 — 숫자는 왼쪽 큰 글자
def adm(num, unit, label, note, hot=False):
    col = ORANGE if hot else NAVY
    return f"""
<div style="display:flex;gap:34px;align-items:flex-start;margin-top:40px">
<div style="flex:none;width:300px;line-height:1;color:{col}"><span style="font-size:104px;font-weight:800;letter-spacing:-5px">{num}</span><span style="font-size:48px;font-weight:800;letter-spacing:-1px;margin-left:6px">{unit}</span></div>
<div style="padding-top:14px"><p class="body" style="font-weight:700">{label}</p><p class="small" style="margin-top:6px">{note}</p></div></div>"""

G4 = f"""
<h1 style="margin-top:48px;font-size:88px">갈래가 다르면<br>입시도 달라요.</h1>
<p class="body" style="margin-top:30px">공학계는 교과 성적과 학생부를 보는 전형이 중심이에요.</p>
{adm("90", "%", "실기 — 미술계", "목원대 게임콘텐츠학과 실기전형<br>학생부 10% + 실기 90%")}
{adm("88", "명", "면접전형 — 콘텐츠·융합계", "청강대 게임콘텐츠스쿨, 포트폴리오로 평가", True)}
<p class="lead" style="margin-top:auto;padding-bottom:40px">성적이 걱정이면 볼 곳은<br><b style="color:{ORANGE}">미술계·콘텐츠계의 포트폴리오·면접 전형</b>이에요.</p>
<p class="small" style="padding-bottom:40px">출처: 목원대 2027학년도 수시 모집요강, ZDNet Korea 2026.09.09</p>
"""

# 5 고르는 순서 — 실제 순서이므로 번호 사용
G5 = f"""
<h1 style="margin-top:48px;font-size:88px">고르는 순서는<br>거꾸로예요.</h1>
{step(1, "하고 싶은 일부터 정해요", "코드가 좋으면 프로그래머, 그리는 게 좋으면 아티스트,<br>규칙과 이야기를 짜는 게 좋으면 기획자", True)}
{step(2, "그 직군이 어느 갈래인지 확인해요")}
{step(3, "학교별로 세 가지를 비교해요", "모집요강의 계열 표기, 학과 교과목, 지원할 전형의 반영 비율")}
"""

# 6 상담
G6 = f"""
<h1 style="margin-top:60px;font-size:92px">어느 갈래가 맞는지,<br>거기서 내 성적으로<br>되는 전형은 뭔지</h1>
<p class="lead" style="margin-top:44px">관심 학교 모집요강을 같이 놓고 봐 드려요.<br>게임과든 미대든 그림으로 가는 학과라면요.</p>
<div class="body" style="margin-top:72px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ───────────────────────── 05 청강대 면접전형, 준비 순서 (2026-10-31, 6장) ─────────────────────────
# 근거: posts/2026-10-06_청강대-게임과-포트폴리오 (ZDNet Korea 2026.09.09 — 2027학년도 정원 238명, 면접전형 수시 1차 88·2차 50명,
# 실기전형 60명·4절지 4시간, 서류 2배수→심층 면접 15분 이내, 원본 지참, 분야별 제출물; 전문대 수시 2차 접수 11.11~25).
# 기억 요소 = 거대한 '15분'. 상자 없음. 번호는 실제 순서(면접 진행 3단계·준비 순서 4단계)에만. 오렌지는 장마다 한 곳. 문구는 humanize-korean light 윤문본.
C_CHIP, C_SERIES = "입시", "청강대 면접전형, 준비 순서"

# 1 표지 — 거대한 '15분'
C1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">청강대 게임콘텐츠스쿨 면접, 1인당</div>
<div style="margin-top:8px;display:flex;align-items:baseline;color:{NAVY};white-space:nowrap">
  <span style="font-size:420px;line-height:.86;font-weight:800;letter-spacing:-20px;margin-left:-14px">15</span>
  <span style="font-size:124px;font-weight:800;letter-spacing:-4px;margin-left:14px">분</span>
</div>
<h1 style="margin-top:96px;font-size:84px">내 작품을 <span class="mark">말로</span><br>설명해야 해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">그림만 잘 그리면 될 줄 알았다면<br>준비 순서를 다시 잡아야 해요.</p>
"""

# 2 면접전형으로 138명 — 숫자는 왼쪽 큰 글자
C2 = f"""
<h1 style="margin-top:48px;font-size:88px">면접전형으로<br>138명을 뽑아요.</h1>
<p class="small" style="margin-top:18px;font-size:30px">2027학년도 게임콘텐츠스쿨 정원 238명 중에서요.</p>
{adm("88", "명", "수시 1차 면접전형", "포트폴리오를 포함한 서류 + 심층 면접")}
{adm("50", "명", "수시 2차 면접전형", "11월 접수, 아직 남아 있는 길", True)}
<p class="body" style="margin-top:40px">실기전형(60명)은 시험장에서 4절지에<br>4시간 동안 그려요. 면접전형은 미리 만든<br>작품으로 평가받아서 그림 말고<br>기획·프로그래밍으로도 지원할 수 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: ZDNet Korea 2026.09.09 (2027학년도 모집 내용)</p>
"""

# 3 진행 — 실제 순서이므로 번호 사용
C3 = f"""
<h1 style="margin-top:48px;font-size:88px">면접은<br>이렇게 진행돼요.</h1>
{step(1, "서류 심사로 2배수를 골라요", "포트폴리오는 필수예요")}
{step(2, "심층 면접, 1인당 15분 이내", "제출한 작품을 놓고 물어봐요", True)}
{step(3, "면접 당일 원본을 가져가요", "제출한 포트폴리오의 원본을 꼭 챙겨요")}
<p class="lead" style="margin-top:auto;padding-bottom:40px">15분은 생각보다 짧아요. 작품마다<br>왜 만들었는지, 어떻게 만들었는지, 다시 만든다면<br>뭘 바꿀지를 <b style="color:{ORANGE}">1분 안에</b> 말할 수 있어야 해요.</p>
"""

# 4 분야별 제출물 — 순서가 아니므로 번호 없음
def submit(name, text, hot=False):
    return f"""
<div style="margin-top:30px;display:flex;gap:30px;align-items:baseline">
<div style="flex:none;width:300px;font-size:56px;font-weight:800;letter-spacing:-2px;line-height:1.1;color:{ORANGE if hot else NAVY}">{name}</div>
<p class="body" style="font-weight:600">{text}</p></div>"""

C4 = f"""
<h1 style="margin-top:48px;font-size:88px">분야마다<br>내는 게 달라요.</h1>
{submit("기획", "창작기획서, A4 50매 이내")}
{submit("그래픽", "창작물 이미지와 제작 과정", True)}
{submit("프로그래밍", "핵심 소스 코드와 기술명세서")}
{submit("QA&amp;비즈니스", "역기획서와 테스트 케이스")}
<p class="body" style="margin-top:52px">완성작만 모아 두면 그래픽은 빈칸이 생겨요.<br>스케치와 중간 과정까지 같이 내야 하거든요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">2027학년도 기준. 세부 형식은 해당 연도 모집요강과 가이드북에서 확인하세요.</p>
"""

# 5 준비 순서 — 접수일에서 거꾸로, 실제 순서이므로 번호 사용
C5 = f"""
<h1 style="margin-top:48px;font-size:88px">접수일에서<br>거꾸로 잡아요.</h1>
<p class="lead" style="margin-top:18px;color:{MIST}">수시 2차 원서접수 <b style="color:{ORANGE}">11월 11일~25일</b></p>
{step(1, "이번 주", "지원 분야를 하나로 정하고 모집요강의 제출 형식을 확인해요")}
{step(2, "접수 전까지", "기존 작품 중 분야에 맞는 것을 고르고<br>제작 과정·설명 문서를 채워요")}
{step(3, "접수 후 면접까지", "작품마다 1분 설명을 만들고 예상 질문으로 모의 면접을 해요")}
{step(4, "면접 당일", "제출본과 같은 원본을 따로 챙겨요")}
"""

# 6 상담
C6 = f"""
<h1 style="margin-top:60px;font-size:92px">내 작품으로<br>면접전형, 될까요?</h1>
<p class="lead" style="margin-top:44px">지금 가진 작품을 같이 보고<br>지원 분야와 접수까지의 순서를 정리해 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""


# ───────────────────────── 06 게임회사 신입, 뭘 준비할까? (2026-11-01 로컬 세션, 6장) ─────────────────────────
# 대상은 취업(비전공·직장인·졸업반). 기억 요소 = 거대한 숫자 '5'(직군 다섯). 상자 없음. 번호는 실제 순서(채용 3단계)에만.
# 수치·사실은 posts/2026-10-03_게임회사-취업-준비 (2025 대한민국 게임백서 2024년 실적 보도, 넥슨 2026 넥토리얼 보도 2026.08.25,
# 게임사 공개 채용 자료)에서만. 학력·연봉·합격률처럼 글에 없는 수치는 쓰지 않는다. 문구는 humanize-korean 검수본.
J_CHIP, J_SERIES = "취업", "게임회사 신입, 뭘 준비할까?"

# 1 표지 — 거대한 '5'
J1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임회사 신입 채용, 직군은</div>
<div style="margin-top:8px;display:flex;align-items:baseline;color:{NAVY};white-space:nowrap">
  <span style="font-size:420px;line-height:.86;font-weight:800;letter-spacing:-20px;margin-left:-14px">5</span>
  <span style="font-size:124px;font-weight:800;letter-spacing:-4px;margin-left:14px">갈래</span>
</div>
<h1 style="margin-top:96px;font-size:84px">포트폴리오보다<br><span class="mark">직군</span>을 먼저 정해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">학력보다 직군에 맞는 결과물로<br>뽑는 회사가 많아요.</p>
"""

# 2 다섯 직군과 준비물 — 순서가 아니므로 번호 없음
J2 = f"""
<h1 style="margin-top:48px;font-size:88px">다섯 직군,<br>준비물이 달라요.</h1>
{submit("기획", "기획서, 기존 게임 분석서")}
{submit("프로그래밍", "직접 만든 게임과 코드(GitHub)", True)}
{submit("아트", "지원 직군에 맞춘 작품집")}
{submit("QA", "테스트 케이스, 버그 리포트 예시")}
{submit("사업·운영", "게임 운영·지표 분석 자료")}
<p class="body" style="margin-top:52px">기획·프로그래밍·아트가 게임을 만들고<br>QA가 품질을 확인하고 사업·운영이 서비스해요.</p>
"""

# 3 업계 규모 — 숫자는 왼쪽 큰 글자
J3 = f"""
<h1 style="margin-top:48px;font-size:88px">일하는 사람은<br>8만 7천여 명.</h1>
<p class="small" style="margin-top:18px;font-size:30px">2024년 8만 7,576명. 1년 사이 3.1% 늘었어요.</p>
{fact("62", "%", "제작·배급업에서 일해요", "5만 4,285명. 게임을 개발하고<br>서비스하는 쪽이에요", True)}
{fact("23.8", "조", "국내 게임산업 매출", "2024년, 23조 8천억 원 규모")}
<p class="lead" style="margin-top:auto">성장이 예전보다 느려졌다는 분석도 있어요.<br>막연한 기대 대신 지원할 직군의 공고를<br>직접 보면서 준비해야 해요.</p>
<p class="small" style="margin-top:22px;padding-bottom:40px">출처: 2025 대한민국 게임백서(2024년 실적) 보도 기준</p>
"""

# 4 채용 3단계 — 실제 순서이므로 번호 사용
J4 = f"""
<h1 style="margin-top:48px;font-size:88px">신입 채용은<br>세 단계예요.</h1>
{step(1, "서류·포트폴리오", "지원서와 직군별 결과물을 함께 내요")}
{step(2, "직무 테스트", "개발은 코딩, 아트는 실기, 기획은 과제", True)}
{step(3, "면접", "포트폴리오 작업 과정을 설명하고<br>팀·인사 면접이 이어져요")}
<p class="body" style="margin-top:52px">방식은 해마다 바뀌어요. 넥슨은 2026년 신입<br>프로그래머 인턴십에서 코딩 테스트를 AI 면접으로<br>바꾸고 AI 활용 역량 평가를 새로 넣었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 넥슨 2026 넥토리얼 모집 보도 (2026.08.25)</p>
"""

# 5 직군별 포트폴리오 — 순서가 아니므로 번호 없음
J5 = f"""
<h1 style="margin-top:48px;font-size:88px">양보다<br>직군과의 적합도예요.</h1>
{submit("프로그래머", "플레이할 수 있는 게임 1~2개와 코드,<br>내가 만든 부분을 짧게 설명")}
{submit("아티스트", "스케치부터 완성까지의 과정,<br>3D는 여러 각도에서", True)}
{submit("기획자", "시스템 기획서 1편과 게임 분석서,<br>숫자로 쓴 밸런스 표")}
{submit("QA", "테스트 케이스와<br>재현 절차가 분명한 버그 리포트")}
<p class="lead" style="margin-top:auto;padding-bottom:40px">결과물만 늘어놓지 말고 어떤 문제를<br>어떻게 풀었는지가 보여야 해요.</p>
"""

# 6 상담
J6 = f"""
<h1 style="margin-top:60px;font-size:92px">비전공인데<br>게임회사, 될까요?</h1>
<p class="lead" style="margin-top:44px">가고 싶은 직군의 채용 공고를 같이 보며<br>포트폴리오 준비 순서를 잡아 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""


# ───────────────────────── 07 게임원화가, 뭘 그려야 할까? (2026-11-02 로컬 세션, 6장) ─────────────────────────
# 대상은 취업·진로(그림 좋아하는 고등학생·취준생). 기억 요소 = 거대한 글자 '설계도'(원화는 감상용 그림이 아니라 설계도).
# 상자 없음. 번호는 실제 순서(기획서→원화→3D, 연습 5단계)에만. 오렌지는 장마다 한 곳.
# 수치·사실은 posts/2026-10-04_게임원화가-되는-법 (인벤 현직자 인터뷰, 한국콘텐츠진흥원 게임국가기술자격 안내)에서만.
# 연봉·채용 인원·합격률처럼 글에 없는 수치는 쓰지 않는다. 문구는 humanize-korean 검수본.
A_CHIP, A_SERIES = "취업", "게임원화가, 뭘 그려야 할까?"

# 1 표지 — 거대한 '설계도'
A1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임원화가가 그리는 건 그림이 아니라</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:280px;line-height:.9;font-weight:800;letter-spacing:-14px;margin-left:-10px">설계도</span>
</div>
<h1 style="margin-top:96px;font-size:84px">멋진 그림보다<br><span class="mark">분명한</span> 그림이 먼저예요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">3D·2D 담당자가 보고 그대로<br>만들 수 있어야 하거든요.</p>
"""

# 2 원화가 쓰이는 자리 — 기획서→원화→3D 실제 순서이므로 번호 사용
A2 = f"""
<h1 style="margin-top:48px;font-size:88px">글을 처음<br>그림으로 바꿔요.</h1>
{step(1, "기획서", "'푸른 망토를 두른 견습 마법사'<br>같은 글만 있어요")}
{step(2, "원화", "이 글을 처음 그림으로 바꾸는 사람이<br>원화가예요", True)}
{step(3, "3D·애니메이션", "모델러가 그림을 보고 모델을 만들고<br>애니메이터가 움직임을 붙여요")}
<p class="body" style="margin-top:52px">그래서 분위기만 멋진 것보다 모양·색·재질이<br>다른 사람이 헷갈리지 않을 만큼<br>분명한 게 더 중요해요.</p>
"""

# 3 캐릭터와 배경 — 순서가 아니므로 번호 없음
A3 = f"""
<h1 style="margin-top:48px;font-size:88px">캐릭터와 배경,<br>중심을 하나 둬요.</h1>
{submit("캐릭터", "외형·의상·무기·표정.<br>인체 구조와 옷 주름, 실루엣 감각", True)}
{submit("배경", "마을·던전·건물·소품.<br>원근법과 구도, 빛과 색")}
<p class="body" style="margin-top:52px">처음부터 딱 정할 필요는 없지만<br>포트폴리오를 만들 땐 한쪽에 무게를 둬요.</p>
<p class="lead" style="margin-top:auto">신입은 보통 정해진 콘셉트를 받아<br>아이템이나 소품처럼 구체적인 물건을<br>그리는 일부터 시작해요.</p>
<p class="small" style="margin-top:22px;padding-bottom:40px">출처: 인벤 게임 원화가 현직자 인터뷰</p>
"""

# 4 연습 5단계 — 실제 순서이므로 번호 사용
A4 = f"""
<h1 style="margin-top:48px;font-size:88px">채색 욕심보다<br>형태가 먼저예요.</h1>
{step(1, "인체·크로키", "1~2분 안에 사람 동작 잡기, 매일 조금씩")}
{step(2, "원근·구도", "상자, 건물, 소품을 원근법으로")}
{step(3, "명암·색", "빛 방향에 따라 어둡고 밝은 단계 나누기")}
{step(4, "디지털 툴", "포토샵 같은 프로그램의 레이어·브러시")}
{step(5, "설정 디자인", "같은 캐릭터를 여러 버전으로 그리고<br>검은 실루엣만 봐도 구분되는지 확인", True)}
"""

# 5 포트폴리오 네 가지 — 순서가 아니므로 번호 없음
A5 = f"""
<h1 style="margin-top:48px;font-size:88px">회사는 이걸 봐요.<br>"바로 제작에 쓸 수 있나?"</h1>
{submit("설정 시트", "앞·옆·뒤, 의상 디테일, 색상표", True)}
{submit("배경·소품", "공간 하나와 그 안의 소품까지")}
{submit("작업 과정", "아이디어 스케치 여러 장과<br>최종안을 고른 이유")}
{submit("장르 맞춤", "실사풍 RPG와 캐주얼 게임은<br>원하는 그림이 달라요")}
<p class="lead" style="margin-top:auto;padding-bottom:40px">서류 다음엔 정해진 시간 안에 그리는<br>아트 테스트를 보는 곳이 많아요. 시간을 재고<br>설정화 한 장을 끝내는 연습을 해 두세요.</p>
"""

# 6 상담
A6 = f"""
<h1 style="margin-top:60px;font-size:92px">그림은 많은데<br>원화가, 될까요?</h1>
<p class="lead" style="margin-top:44px">지금까지 그린 그림을 같이 보고<br>캐릭터·배경 방향과 연습 순서를 잡아 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""


# ───────────────────────── 08 게임 3D 모델링, 툴 3개로 시작해요 (2026-11-03, 6장) ─────────────────────────
# 수치·사실은 posts/2026-10-13_게임-3D-모델링 (각 프로그램 공식 안내, 게임 에셋 제작 워크플로)에서만.
# 교육용 라이선스는 조건이 바뀌므로 '공식 페이지 확인'으로만 쓴다. 문구는 humanize-korean 검수본.
M_CHIP, M_SERIES = "진로", "게임 3D 모델링, 툴 3개로 시작해요"

# 1 표지 — 거대한 '소품부터'
M1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">3D 모델링 첫 작품은 캐릭터가 아니라</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-12px;margin-left:-8px">소품부터</span>
</div>
<h1 style="margin-top:96px;font-size:84px">검 한 자루를<br><span class="mark">게임에 넣는</span> 데까지.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">맥스·지브러쉬·서브스턴스를<br>한 바퀴 돌려 보는 게 먼저예요.</p>
"""

# 2 게임용 3D가 다른 이유 — 순서가 아니므로 번호 없음
M2 = f"""
<h1 style="margin-top:48px;font-size:88px">게임은 1초에 수십 번<br>화면을 새로 그려요.</h1>
<p class="body" style="margin-top:40px">영화 CG는 한 장면을 오래 계산해도 되지만<br>게임은 그럴 수 없어요. 그래서 모델을<br>무겁게 만들 수가 없어요.</p>
{submit("하이폴리", "디테일을 마음껏 넣은<br>무거운 원본")}
{submit("로우폴리", "면을 줄여 정리한,<br>게임에서 실제로 쓰는 모델", True)}
{submit("베이킹", "원본의 울퉁불퉁한 디테일을<br>가벼운 모델용 그림으로 옮기기")}
<p class="lead" style="margin-top:auto;padding-bottom:40px">이 셋만 알아도 게임 3D가<br>어떻게 돌아가는지 감이 와요.</p>
"""

# 3 프로그램 세 개의 역할 — 순서가 아니므로 번호 없음
M3 = f"""
<h1 style="margin-top:48px;font-size:88px">프로그램 셋이<br>역할을 나눠요.</h1>
{submit("3ds Max", "모양 잡기, 면 정리, UV까지.<br>뼈대를 만드는 프로그램", True)}
{submit("지브러쉬", "찰흙처럼 조각해서 근육,<br>옷 주름, 갑옷 흠집을 넣어요")}
{submit("서브스턴스<br>페인터", "디테일을 굽고 녹슨 쇠·가죽·나무<br>같은 재질을 칠해요")}
<p class="body" style="margin-top:52px">3ds Max는 자격이 되는 학생이면<br>교육용 라이선스를 받을 수 있어요.<br>조건은 공식 교육 페이지에서 확인하세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Autodesk·Maxon·Adobe 공식 안내 (2026.10.13 확인)</p>
"""

# 4 제작 6단계 — 실제 순서이므로 번호 사용
M4 = f"""
<h1 style="margin-top:36px;font-size:84px">만드는 순서, 여섯 단계.</h1>
{step(1, "기본 형태 · 3ds Max", "비율과 큰 덩어리 잡기")}
{step(2, "디테일 조각 · 지브러쉬", "주름, 근육, 흠집")}
{step(3, "리토폴로지 · 3ds Max", "게임용 가벼운 모델로 면 다시 정리")}
{step(4, "UV 펼치기 · 3ds Max", "3D 표면을 평면으로, 귤껍질 까듯이")}
{step(5, "베이킹·텍스처 · 서브스턴스", "디테일 굽고 색·거칠기·금속감 칠하기")}
{step(6, "엔진 확인 · 유니티·언리얼", "실제 게임 화면에서 점검", True)}
"""

# 5 첫 작품 3단계 — 실제 순서이므로 번호 사용
M5 = f"""
<h1 style="margin-top:48px;font-size:88px">캐릭터부터 하면<br>중간에 멈추기 쉬워요.</h1>
<p class="body" style="margin-top:30px">인체 구조·면 정리·뼈대 넣기가 한꺼번에 몰리거든요.</p>
{step(1, "소품 하나", "검, 상자, 랜턴을 맥스에서<br>서브스턴스까지 한 바퀴", True)}
{step(2, "소품 세트", "대장간, 방 한 칸. 크기·스타일 맞추기")}
{step(3, "캐릭터·생물", "지브러쉬 조각과 인체 구조")}
<p class="body" style="margin-top:44px;font-weight:600">포트폴리오엔 완성 이미지 말고도 격자선 화면,<br>하이·로우폴리 비교, 텍스처 맵,<br>엔진 안 스크린샷까지 넣어요.</p>
"""

# 6 상담
M6 = f"""
<h1 style="margin-top:60px;font-size:92px">유튜브 보고 따라 하다<br>멈췄다면?</h1>
<p class="lead" style="margin-top:44px">목표에 맞춰 첫 작품과<br>맥스·지브러쉬·서브스턴스 연습 순서를<br>같이 정해 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""


# ───────────────────────── 09 유니티 입문, 어디서부터? (2026-11-04 로컬 세션, 6장) ─────────────────────────
# 목표는 상담 유입. 수치·사실은 posts/2026-10-19_유니티-입문 (Unity 공식 가격·플랜 안내 2026.10.19 확인, 시작 5단계, C# 기초, 독학 vs 과정)과
# brand/profile.md(게임프로그래밍(유니티) 과정은 고용24 등록, 입과 전 상담+간단한 실기)에서만. 훈련비·자부담 금액은 쓰지 않는다.
# 기억 요소 = 거대한 글자 '끝까지'(튜토리얼 따라 하기가 아니라 작은 게임 하나를 끝까지). 오렌지는 장마다 한 곳.

U_CHIP, U_SERIES = "취업", "유니티 입문, 어디서부터?"

# 1 표지 — 거대한 '끝까지'
U1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">튜토리얼은 따라 할 때만 되고 혼자선 안 된다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-12px;margin-left:-8px">끝까지</span>
</div>
<h1 style="margin-top:96px;font-size:84px">작은 게임 하나를<br><span class="mark">완성하는</span> 게 먼저예요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">유니티는 무료로 시작하고<br>C#은 다섯 가지만 알면 돼요.</p>
"""

# 2 무료 플랜 — 숫자 하나
U2 = f"""
<h1 style="margin-top:48px;font-size:88px">유니티,<br>돈 내야 하나요?</h1>
{fact("20", "만 달러", "지난 12개월 매출·자금이 이 아래면", "Unity Personal 플랜 무료 (2026년 기준)", True)}
<p class="body" style="margin-top:56px">개인이나 작은 팀은 여기에 다 들어가요.<br>Unity 6부터는 Personal도 시작 화면(스플래시)을<br>끌 수 있고, 한때 논란이던 '런타임 요금'은<br>취소됐어요.</p>
<p class="body" style="margin-top:40px">유니티는 모바일·PC 게임에 두루 쓰이고<br>스크립트는 C#으로 써요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity 공식 가격·플랜 안내 (2026.10.19 확인)<br>조건은 바뀔 수 있어요. 공식 가격 페이지에서 확인하세요.</p>
"""

# 3 시작 5단계 — 실제 순서이므로 번호 사용
U3 = f"""
<h1 style="margin-top:36px;font-size:84px">시작은 다섯 단계예요.</h1>
{step(1, "Unity Hub 설치", "에디터 버전 고르고 2D·3D 템플릿으로 새 프로젝트")}
{step(2, "에디터 화면 익히기", "Scene·Game·Hierarchy·Inspector·Project 다섯 창")}
{step(3, "오브젝트와 컴포넌트", "모든 건 오브젝트, 기능은 컴포넌트를 붙여서")}
{step(4, "C# 스크립트로 움직이기", "키 입력으로 캐릭터 이동, 부딪히면 점수")}
{step(5, "작은 게임 완성", "시작 화면부터 게임 오버까지, 빌드까지", True)}
"""

# 4 C# 다섯 가지 — 순서가 아니므로 번호 없음
U4 = f"""
<h1 style="margin-top:48px;font-size:88px">C#은 이만큼만<br>알면 시작돼요.</h1>
{submit("변수", "점수·체력·속도 저장")}
{submit("조건문<br>반복문", "충돌 판정, 적 여러 마리 처리")}
{submit("함수<br>클래스", "기능 묶기, 스크립트 구조", True)}
<p class="body" style="margin-top:52px">Start()는 시작할 때 한 번,<br>Update()는 매 프레임마다 실행돼요.<br>이것만 이해해도 입문 예제는 따라가요.</p>
<p class="lead" style="margin-top:auto;padding-bottom:40px">나머지는 게임을 만들면서<br>필요할 때 익히면 돼요.</p>
"""

# 5 독학 vs 과정 — 핵심 한 줄만 오렌지 선
U5 = f"""
<h1 style="margin-top:48px;font-size:88px">독학으로<br>충분할까요?</h1>
<p class="body" style="margin-top:40px">취미로 만들어 보는 정도면<br>Unity Learn 무료 튜토리얼로 충분해요.</p>
<div style="margin-top:48px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">기한 안에 포트폴리오를<br>끝내야 한다면 달라요.</div>
<p class="body" style="margin-top:14px">코드 리뷰와 진도 관리가 있는<br>환경이 도움이 돼요.</p>
</div>
<p class="body" style="margin-top:48px">대전점 게임프로그래밍(유니티) 과정은<br>고용24 등록 과정이라 내일배움카드로<br>들을 수 있어요. 입과 전에 상담과<br>간단한 실기로 기초를 확인해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">순서는 상담 → 과정 확인 → 카드 신청. 훈련비·자부담은 고용24에서 과정명으로 확인하세요.</p>
"""

# 6 상담
U6 = f"""
<h1 style="margin-top:60px;font-size:92px">따라 할 때만 되고<br>혼자선 안 된다면?</h1>
<p class="lead" style="margin-top:44px">C# 기초 정리부터 첫 미니 게임,<br>국비 과정이 되는지까지<br>상담에서 같이 봐 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""


# ───────────────────────── 10 언리얼 입문, 블루프린트부터 (2026-11-05, 6장) ─────────────────────────
# 수치·사실은 posts/2026-11-01_언리얼-엔진-입문 (에픽게임즈 라이선스·FAQ, 언리얼 엔진 5.8 공식 문서, 게임잡·더팀스 공고, 2026.11.01 확인) 에서만.
E_CHIP, E_SERIES = "취업", "언리얼 입문, 블루프린트부터"

# 1 표지 — 거대한 '블루프린트'
E1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">유니티 쓰다 넘어오든 처음이든, 첫 달은</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:168px;line-height:.95;font-weight:800;letter-spacing:-9px;margin-left:-6px">블루프린트</span>
</div>
<h1 style="margin-top:96px;font-size:84px">코드 없이 엔진 구조를<br><span class="mark">먼저</span> 익혀요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">언리얼은 무료로 시작하고<br>C++는 둘째 달부터 붙여요.</p>
"""

# 2 무료 조건 — 숫자 하나
E2 = f"""
<h1 style="margin-top:48px;font-size:88px">언리얼,<br>돈 내야 하나요?</h1>
{fact("100", "만 달러", "제품 하나의 총매출이 이 아래면", "로열티 0 · 넘는 부분에만 5% (2026년 기준)", True)}
<p class="body" style="margin-top:56px">배우는 단계에서는 돈 들 일이 없어요.<br>에픽게임즈 스토어에서 판 매출은<br>로열티가 면제되고요.</p>
<p class="body" style="margin-top:40px">지금 최신은 5.8이에요. 언리얼 6은<br>2027년 말 얼리 액세스 예고라<br>기다릴 이유는 없어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 에픽게임즈 언리얼 엔진 라이선스·FAQ (2026.11.01 확인)<br>조건은 바뀔 수 있어요. 출시 전에 공식 라이선스 페이지를 확인하세요.</p>
"""

# 3 유니티와 차이 — 순서가 아니므로 번호 없음
E3 = f"""
<h1 style="margin-top:48px;font-size:88px">유니티와<br>뭐가 다른가요?</h1>
{submit("규칙<br>쓰는 법", "유니티는 C# 한 가지<br>언리얼은 블루프린트 + C++", True)}
{submit("무료<br>조건", "유니티 연매출 20만 달러 이하<br>언리얼 제품 매출 100만 달러까지")}
{submit("PC<br>부담", "유니티는 보통 노트북<br>언리얼은 메모리 32GB 권장")}
<p class="body" style="margin-top:48px">PC·콘솔 실사 그래픽이 목표면<br>언리얼을 먼저 켜는 게 자연스러워요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity 플랜 안내(2026.10)·언리얼 엔진 5.8 공식 문서(2026.11.01 확인). 언리얼 권장 사양은 메모리 32GB, 그래픽 메모리 8GB 이상.<br>어느 쪽이 더 좋다는 뜻은 아니에요.</p>
"""

# 4 배우는 순서 5단계 — 실제 순서이므로 번호 사용
E4 = f"""
<h1 style="margin-top:36px;font-size:84px">순서는 다섯 단계예요.</h1>
{step(1, "템플릿 고치기 (2~4주)", "3인칭 템플릿을 블루프린트로, 액터·컴포넌트·이벤트")}
{step(2, "작은 게임 완성 (1~2개월)", "시작 화면부터 게임 오버까지, 실행 파일로")}
{step(3, "C++ 도입 (1~2개월)", "캐릭터·아이템 클래스를 C++로, 블루프린트에서 상속")}
{step(4, "장르 다른 게임 하나 더", "액션 다음엔 퍼즐이나 레이싱")}
{step(5, "포트폴리오 정리", "플레이 영상·실행 파일·깃허브·해결 과정 문서", True)}
"""

# 5 공고와 국비 — 핵심 한 줄만 오렌지 선
E5 = f"""
<h1 style="margin-top:48px;font-size:88px">신입 공고,<br>어디까지 요구하나요?</h1>
<p class="body" style="margin-top:40px">확인한 신입·인턴 공고 두 건은<br>모두 C++와 포트폴리오를 적었어요.<br>1차 면접에 코딩 테스트를 넣은 곳도 있고요.</p>
<div style="margin-top:48px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">블루프린트만으로는<br>프로그래머 지원이 어려워요.</div>
<p class="body" style="margin-top:14px">둘째 달부터는 C++를 꼭 넣어야 해요.</p>
</div>
<p class="body" style="margin-top:48px">대전점 게임프로그래밍 과정은 유니티·언리얼을<br>모두 다뤄요. 고용24 등록 국비 과정은<br>유니티 기준이라 언리얼 중심이면<br>상담에서 과정 구성을 먼저 확인해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 하이퍼센트 신입 공고(2026.09 등록)·더팀스 웹젠레드스타 공고. 순서는 상담 → 과정 확인 → 카드 신청.</p>
"""

# 6 상담
E6 = f"""
<h1 style="margin-top:60px;font-size:92px">유니티로 갈지<br>언리얼로 갈지 고민이라면?</h1>
<p class="lead" style="margin-top:44px">가고 싶은 회사 공고를 같이 열어 보고<br>엔진 선택부터 C++ 비중,<br>국비 과정 여부까지 봐 드려요.</p>
<div class="body" style="margin-top:80px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ───────────────────────── 11 3D 애니메이터, 신입 문은 리깅부터 (2026-11-06) ─────────────────────────
# 근거: posts/2026-11-02_게임-3D-애니메이터-되는-법 (게임잡 시프트업 2026.10.13·스마일게이트 2026.10.12 공고,
# 크래프톤 채용 공고, Unity 6.6 매뉴얼·에픽 Control Rig 문서, Animworks 쇼릴 가이드 2026.03, brand/profile.md)
# 기억 요소 = 거대한 글자 '리깅'. 상자 없음. 번호는 실제 순서(배우는 5단계)에만. 오렌지는 장마다 한 곳.
R_CHIP, R_SERIES = "취업", "3D 애니메이터, 리깅부터"

# 1 표지 — 거대한 '리깅'
R1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">캐릭터를 움직이게 하고 싶다면, 첫 문은</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-10px;margin-left:-8px">리깅</span>
</div>
<h1 style="margin-top:90px;font-size:84px">애니메이터 자리는<br>경력을 <span class="mark">먼저</span> 봤어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">2026년 10월 게임사 공고 세 건 기준,<br>경력 무관 자리는 리깅 담당이었어요.</p>
"""

# 2 세 직군 — 순서가 아니므로 번호 없음
R2 = f"""
<h1 style="margin-top:48px;font-size:88px">같은 팀인데<br>직군이 셋이에요.</h1>
{submit("애니<br>메이터", "캐릭터 동작·전투 연출<br>시프트업 공고는 경력 3년 이상")}
{submit("리거", "뼈대·스킨·컨트롤러 제작<br>스마일게이트 공고는 경력 무관", True)}
{submit("테크니컬<br>애니메이터", "리깅 툴·엔진 애니메이션 시스템<br>크래프톤 공고는 경력 4년 이상")}
<p class="body" style="margin-top:44px">리거 자리는 계약 1년이었지만 신입도 지원할 수 있었고<br>서류 뒤에 과제 테스트가 있을 수 있다고 적혀 있었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 시프트업(2026.10.13 등록)·스마일게이트(2026.10.12 등록) 공고, 크래프톤 채용 공고 (2026.11.02 확인)<br>세 건을 본 결과라 회사마다 달라요. 지원 전에 공고 원문을 확인하세요.</p>
"""

# 3 리깅과 애니메이션의 차이 — 핵심 한 줄만 오렌지 선
R3 = f"""
<h1 style="margin-top:48px;font-size:88px">리깅이랑 애니메이션,<br>뭐가 다른가요?</h1>
{submit("리깅", "모델 안에 뼈대를 넣고 표면을 붙인 뒤<br>움직일 손잡이(컨트롤러)를 다는 일")}
{submit("애니<br>메이션", "그 손잡이를 시간 축에서 움직여<br>동작의 타이밍과 무게감을 만드는 일")}
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">인형에 관절과 줄을 다는 일,<br>그 인형을 연기시키는 일.</div>
</div>
<p class="body" style="margin-top:48px">캐릭터 하나가 화면에서 움직이기까지는<br>모델링 → 리깅 → 애니메이션 → 엔진 구현<br>네 단계를 거쳐요. 작은 회사는 한 사람이<br>리깅과 애니메이션을 같이 맡기도 해요.</p>
"""

# 4 배우는 순서 5단계 — 실제 순서이므로 번호 사용
R4 = f"""
<h1 style="margin-top:36px;font-size:84px">툴보다 움직임의 원리가 먼저예요.</h1>
{step(1, "움직임의 기본 원리", "타이밍·스페이싱·예비 동작, 튀는 공과 추로 시작")}
{step(2, "툴 하나", "3ds Max 또는 Maya, 집에서는 블렌더로 연습해도 돼요")}
{step(3, "리깅 기초", "뼈대·스키닝·간단한 컨트롤러, 처음엔 기성 리그로")}
{step(4, "인게임 동작 세트", "아이들·걷기·달리기·공격·피격을 반복 사이클로", True)}
{step(5, "엔진 구현", "유니티 Animator Controller·언리얼 애니메이션 블루프린트")}
"""

# 5 포트폴리오 — 숫자 하나
R5 = f"""
<h1 style="margin-top:48px;font-size:88px">포트폴리오는<br>영상 하나예요.</h1>
{fact("60", "~90초", "릴 영상 한 편", "신입은 더 짧아도 돼요. 제일 잘 된 클립을 맨 앞에,<br>두 번째로 잘 된 클립을 맨 뒤에", True)}
<p class="body" style="margin-top:48px">넣을 것은 아이들·걷기·달리기·공격·회피,<br>리액션 한두 컷, 엔진 안에서 찍은 화면이에요.<br>클립마다 내가 맡은 범위를 적어요.</p>
<p class="body" style="margin-top:36px">수준이 평균인 클립, 과한 카메라 움직임,<br>눈에 띄는 배경음악은 빼요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Animworks 하비 뉴먼 「Game Animation Showreel」(2026.03)·시프트업 공고의 포트폴리오 안내 (2026.11.02 확인)<br>회사마다 보는 기준이 달라요. 지원 공고의 제출 안내를 먼저 확인하세요.</p>
"""

# 6 상담
R6 = f"""
<h1 style="margin-top:60px;font-size:92px">모델은 만들었는데<br>못 움직이겠다면?</h1>
<p class="lead" style="margin-top:44px">지금 수준을 같이 보고 리깅과 애니메이션 중<br>무엇부터 할지, 첫 릴 영상까지<br>연습 순서를 정리해 드려요.</p>
<p class="body" style="margin-top:40px">대전점 국비(고용24) 과정은<br>게임그래픽·게임프로그래밍·웹툰이에요.<br>순서는 상담 → 과정 확인 → 카드 신청.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ───────────────────────── 세트 12: 게임 QA, 문서 세 개부터 (2026-11-07, 근거 posts/2026-11-04_게임-QA-되는-법) ─────────────────────────
Q_CHIP, Q_SERIES = "취업", "게임 QA, 문서 세 개부터"

# 1 표지 — 거대한 'QA'
Q1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임 많이 한 게 전부라면, 첫 문은</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">QA</span>
</div>
<h1 style="margin-top:90px;font-size:84px">신입 공고는 학력·경력을<br><span class="mark">안</span> 봤어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">넥슨네트웍스·NC소프트·엔씨큐에이 공고 기준,<br>대신 직접 쓴 문서를 봐요.</p>
"""

# 2 QA의 하루 4단계 — 실제 순서이므로 번호 사용
Q2 = f"""
<h1 style="margin-top:48px;font-size:88px">게임을 즐기는 일이 아니라<br>기록하는 일이에요.</h1>
{step(1, "테스트 설계", "기획서를 읽고 어떤 기능을 어떤 조건에서<br>확인할지 테스트 케이스로 적어요")}
{step(2, "테스트 실행", "기능·탐색·호환성 테스트를 적은 대로 돌려요")}
{step(3, "버그 보고", "재현 절차와 기대·실제 결과를 써서<br>기획자·개발자에게 넘겨요", True)}
{step(4, "회귀 확인", "수정된 빌드에서 같은 절차를 다시 돌려요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 넥슨네트웍스 게임QA 인턴 공고(2026.08)·NC소프트 게임QA 신입 공고 (2026.11.04 확인)</p>
"""

# 3 공고가 보는 것 — 순서가 아니므로 번호 없음
Q3 = f"""
<h1 style="margin-top:48px;font-size:88px">공고는 학력 대신<br>이걸 봐요.</h1>
{submit("필수", "학력·경력 무관이 많아요.<br>버그 기술서, 게임 플레이 경력 목록 제출", True)}
{submit("우대", "프로그래밍(C#·Python 등),<br>ISTQB 자격증, 자동화·이슈 관리 도구")}
{submit("형태", "계약직·채용연계형 인턴이 많아요.<br>넥슨네트웍스 인턴은 6개월 뒤 전환 평가")}
<p class="body" style="margin-top:44px">엔씨큐에이는 자기소개서와 함께<br>플레이 경력 목록·버그 기술서를 필수로 받았어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 넥슨네트웍스(2026.01·08)·NC소프트·엔씨큐에이(2025.04 마감)·스마일게이트 Test Engineer(2026.10.23 등록) 공고 (2026.11.04 확인)<br>회사마다 달라요. 지원 전에 공고 원문을 확인하세요.</p>
"""

# 4 지원 전 문서 세 개 — 순서 아님
Q4 = f"""
<h1 style="margin-top:48px;font-size:88px">포트폴리오는<br>문서 세 개예요.</h1>
{submit("버그<br>리포트", "하는 게임 하나로 3개.<br>다른 사람이 똑같이 재현할 수 있게", True)}
{submit("테스트<br>케이스", "기능 하나, 조건별 기대 결과를 표로.<br>20~30개면 구조가 보여요")}
{submit("플레이<br>목록", "어떤 게임을 얼마나 했는지.<br>실력보다 폭과 기록이에요")}
<p class="body" style="margin-top:44px">셋 다 지금 하는 게임 하나로 만들 수 있고<br>공고가 요구하는 버그 기술서·테스트 케이스<br>작성 경험에 그대로 대응해요.</p>
"""

# 5 버그 리포트 — 핵심 한 줄만 오렌지 선
Q5 = f"""
<h1 style="margin-top:48px;font-size:88px">버그 리포트는<br>남이 재현할 수 있게.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">"가끔 멈춘다"는<br>버그 리포트가 아니에요.</div>
</div>
<p class="body" style="margin-top:48px">기본 순서는 일곱 칸이에요.<br>제목 → 환경(기기·OS·빌드 버전) → 재현 절차<br>→ 기대 결과 → 실제 결과 → 발생 빈도<br>→ 첨부(스크린샷·영상).</p>
<p class="body" style="margin-top:36px">느낌으로 적으면 개발자가 원인을 못 찾아요.<br>번호 순서대로 따라 하면 똑같이 나와야 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">ISTQB 기초 레벨(CTFL)은 응시 제한이 없어요. 일정·응시료는 KSTQB 공식 안내에서 확인하세요.</p>
"""

# 6 상담
Q6 = f"""
<h1 style="margin-top:60px;font-size:92px">게임 많이 한 것 말고<br>보여 줄 게 없다면?</h1>
<p class="lead" style="margin-top:44px">하는 게임 하나로 버그 리포트와<br>테스트 케이스부터 같이 써 봐요.</p>
<p class="body" style="margin-top:40px">대전점에 QA 전용 과정은 없어요.<br>게임프로그래밍(유니티)·게임기획 과정에서<br>기획서를 읽고 구조를 파악하는 힘을 길러요.<br>순서는 상담 → 과정 확인 → 카드 신청.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 13 게임 C++, 책 말고 게임 하나 (2026-11-09, posts/2026-11-05_게임-개발-cpp-공부-순서) ----------
P_CHIP, P_SERIES = "취업", "게임 C++, 책 말고 게임 하나"

# 1 표지 — 거대한 'C++'
P1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">책을 두 번 읽어도 게임이 안 만들어진다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">C++</span>
</div>
<h1 style="margin-top:90px;font-size:84px">문법책 끝내기가 아니라<br>게임 <span class="mark">하나</span> 끝내기예요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">언리얼 5.8 문서·게임잡 신입 공고 기준,<br>기초 5단계 뒤 과제 세 개로 확인해요.</p>
"""

# 2 왜 아직 C++인가 — 순서 아님
P2 = f"""
<h1 style="margin-top:48px;font-size:88px">엔진도 공고도<br>아직 C++예요.</h1>
{submit("언리얼", "공식 문서가 C++ 섹션을<br>'C++ 경험이 있다'는 전제로 써요")}
{submit("신입 공고", "하이퍼센트 언리얼 신입, 이스트게임즈<br>클라이언트·서버 공고 키워드에 C++", True)}
{submit("예외", "모바일·유니티 공고(기어세컨드)는<br>C#·유니티 중심, C# 코드 제출")}
<p class="body" style="margin-top:44px">목표가 언리얼·PC·콘솔·서버면 C++,<br>모바일·유니티면 C#부터예요.<br>넥슨 넥토리얼 2026은 "C++ 또는 C#"이었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 언리얼 엔진 5.8 공식 문서, 게임잡 신입 공고(2026.08~09 등록), 넥슨 넥토리얼 2026 모집 안내 (2026.11.05 확인)</p>
"""

# 3 기초 5단계 — 실제 순서이므로 번호
P3 = f"""
<h1 style="margin-top:48px;font-size:88px">기초는 다섯 단계예요.</h1>
{step(1, "변수·제어문·함수", "체력·점수를 담고 턴을 돌려요. 규칙의 뼈대")}
{step(2, "포인터·참조·메모리", "캐릭터 하나를 여러 시스템이 복사 없이 가리켜요")}
{step(3, "클래스·상속·가상함수", "몬스터 공통 클래스. 언리얼 액터·컴포넌트 구조", True)}
{step(4, "STL 컨테이너·알고리즘", "vector·map으로 인벤토리·적 목록. 코딩 테스트 범위")}
{step(5, "스마트 포인터·RAII", "자원을 객체 수명에 묶어 누수를 막아요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">단계마다 책 한 권을 다 읽을 필요는 없어요. 그 단계 문법으로 작은 프로그램 하나가 돌아가면 다음으로.</p>
"""

# 4 확인 과제 세 개 — 순서
P4 = f"""
<h1 style="margin-top:48px;font-size:88px">끝났는지는<br>과제 세 개로 확인해요.</h1>
{step(1, "콘솔 텍스트 게임", "턴제 전투나 텍스트 던전. 클래스로 캐릭터·몬스터,<br>vector로 인벤토리면 1~4단계 확인")}
{step(2, "SFML·SDL 2D 게임", "창을 띄우고 키 입력으로 스프라이트를 움직이는<br>벽돌 깨기·슈팅. 게임 루프를 직접 짜요")}
{step(3, "언리얼 C++ 클래스 한 개", "공식 퀵스타트대로 Actor를 상속해<br>Tick에서 떠서 도는 큐브 하나", True)}
<p class="body" style="margin-top:36px">세 번째까지 되면 신입 공고가 요구하는<br>"C++로 만든 결과물"이 생겨요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 언리얼 5.8 C++ Quick Start·SFML 3.0 튜토리얼 (2026.11.05 확인)</p>
"""

# 5 공고가 보는 것 — 핵심 한 줄 오렌지 선
P5 = f"""
<h1 style="margin-top:48px;font-size:88px">공고는 완독을<br>안 봐요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">코딩 테스트는 있기도 없기도,<br>포트폴리오는 전부 요구했어요.</div>
</div>
<p class="body" style="margin-top:48px">하이퍼센트는 1차 면접에서 간단한 코딩 테스트,<br>넥슨 넥토리얼 2026은 코딩 테스트를 없앴고,<br>엔씨 2026 신입 공채는 프로그래밍 지원자에게<br>온라인 코딩 테스트를 추가했어요.</p>
<p class="body" style="margin-top:36px">준비는 두 갈래예요. STL로 정렬·탐색 문제 풀기,<br>과제 세 개를 깃허브 코드와 플레이 영상으로 정리하기.<br>면접에선 내가 쓴 코드를 설명할 수 있어야 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 하이퍼센트 공고(2026.09), 넥슨 넥토리얼 2026 안내·데일리안(2026.08.26), 토요경제(2025.10.02) (2026.11.05 확인)<br>회사마다 달라요. 지원 전에 공고 원문을 확인하세요.</p>
"""

# 6 상담
P6 = f"""
<h1 style="margin-top:60px;font-size:92px">책은 읽었는데<br>게임이 안 만들어진다면?</h1>
<p class="lead" style="margin-top:44px">지금 어느 단계인지 보고<br>다음 과제 하나를 같이 정해요.</p>
<p class="body" style="margin-top:40px">대전점 게임프로그래밍 과정은 유니티·언리얼을 다뤄요.<br>국비 등록 과정은 유니티 기준이라<br>C++·언리얼 비중은 상담에서 과정 구성으로 확인해요.<br>순서는 상담 → 과정 확인 → 카드 신청.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 14 TV에 나온 게임 기획자 (2026-11-09, MBC 전지적 집착 시점 선공개 fOkis7RA8cw 자막 + posts/2026-10-06_게임기획자-되는-법) ----------
# 영상 장면·캡처 사용 금지(MBC 무단 전재 금지). 자막에서 확인된 말만 글자로 인용한다.
T_CHIP, T_SERIES = "취업", "TV에 나온 게임 기획자"

# 1 표지 — 거대한 '9년'
T1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">전지적 집착 시점에 나온 배그 개발팀 기획자</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">9년</span>
</div>
<h1 style="margin-top:90px;font-size:84px">게임 회사에서 9년,<br>기획자는 <span class="mark">무슨 일</span>을 할까요?</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">MBC 선공개 영상(11/7)에서 나온 말만 모았어요.<br>장면은 안 쓰고 글로만 정리했어요.</p>
"""

# 2 영상에서 확인된 사실 — 순서 아님
T2 = f"""
<h1 style="margin-top:48px;font-size:88px">배그 초창기 멤버,<br>기획과 분석을 맡고 있어요.</h1>
{submit("소속", "크래프톤 PUBG 스튜디오<br>배틀그라운드 개발팀 9년 차, 내년 10주년")}
{submit("맡은 일", "내부에서 기획과 분석 파트를<br>꾸준히 담당하고 있대요", True)}
{submit("상사의 소개", "배그가 커질 때<br>손을 안 거친 게 없는 초창기 멤버")}
<p class="body" style="margin-top:44px">한 게임을 9년 동안 기획하고 분석한 사람이<br>TV에 나온 거예요. 기획자가 무슨 일을 하는지<br>보여 주는 드문 장면이에요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: MBC 「전지적 집착 시점」 선공개 영상 자막 (유튜브 MBCentertainment, 2026.11.07 게시, 11.09 확인)<br>출연자·방송사·크래프톤은 저희 학원과 관계가 없어요.</p>
"""

# 3 기획과 분석 — 일반 직무 구분
T3 = f"""
<h1 style="margin-top:48px;font-size:88px">기획과 분석은<br>이렇게 나뉘어요.</h1>
{step(1, "시스템·콘텐츠 기획", "전투·성장·보상 규칙과 퀘스트를 정하고<br>개발팀이 바로 만들 수 있게 문서로 써요")}
{step(2, "밸런스", "능력치·확률·재화를 엑셀로 맞춰요")}
{step(3, "분석", "플레이 데이터로 어디서 그만두는지,<br>무엇을 고칠지 찾아 기획에 되돌려요", True)}
{step(4, "라이브 운영", "업데이트 뒤 반응을 보고 다시 기획해요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">일반적인 기획 직무 기준(게임기획자 되는 법 글, 현직자 Q&amp;A). 회사마다 이름과 범위가 달라요.</p>
"""

# 4 플레이 2,314시간 — 핵심 한 줄 오렌지 선
T4 = f"""
<h1 style="margin-top:48px;font-size:88px">플레이 2,314시간,<br>그런데 상태창은 꺼요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">표시가 다 켜져 있으면 쉬워지고<br>반복하면 질린대요.</div>
</div>
<p class="body" style="margin-top:48px">기획자는 자기 게임을 '처음 하는 사람'처럼<br>다시 봐야 해요. 그래서 일부러 난이도를 올려요.<br>많이 하는 게 아니라 다르게 보는 게 일이에요.</p>
<p class="body" style="margin-top:36px">주말에도 회사에 있는 장면은<br>방송의 재미 포인트예요.<br>직무의 조건이 아니니 따라 할 필요는 없어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 같은 영상 자막(플레이 타임 2,314시간, 상태창·데미지 표시 끄기). 해석은 저희 설명이에요.</p>
"""

# 5 신입 준비물 — 순서 아님
T5 = f"""
<h1 style="margin-top:48px;font-size:88px">신입은 플레이 시간 말고<br>문서 네 개로 보여 줘요.</h1>
{submit("역기획서", "하는 게임의 시스템 하나를<br>거꾸로 분석해 문서로")}
{submit("시스템 기획서", "새 규칙 하나를<br>예외 상황까지 설계")}
{submit("밸런스 시트", "엑셀로 성장·보상 수치와 근거")}
{submit("분석 1건", "내 플레이 기록이나 공개 지표로<br>'왜 그만두나' 한 장", True)}
<p class="body" style="margin-top:44px">3,000시간을 했다는 말보다<br>그 3,000시간에서 무엇을 봤는지가 포트폴리오예요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">기준: 게임기획자 되는 법 글(현직자 Q&amp;A·채용 콘텐츠, 2026.10). 공고마다 요구 문서가 달라요.</p>
"""

# 6 상담
T6 = f"""
<h1 style="margin-top:60px;font-size:92px">게임은 3,000시간,<br>기획서는 0장이라면?</h1>
<p class="lead" style="margin-top:44px">플레이 기록을 분석 노트로 바꾸는 것부터<br>같이 정해요.</p>
<p class="body" style="margin-top:40px">대전점에 게임기획 과정이 있어요.<br>과정 구성은 상담에서 확인해요.<br>국비 등록 과정은 게임그래픽·게임프로그래밍(유니티)·웹툰이라<br>기획은 상담으로 먼저 확인하는 게 맞아요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 15 배경 원화, 투시부터 (2026-11-11, posts/2026-11-10_게임-배경-원화가-되는-법) ----------
B_CHIP, B_SERIES = "취업", "배경 원화, 투시부터"

# 1 표지 — 거대한 '투시'
B1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">캐릭터는 되는데 배경만 넣으면 무너진다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">투시</span>
</div>
<h1 style="margin-top:90px;font-size:84px">배경 원화의 기초는<br>인체가 아니라 <span class="mark">투시</span>예요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">게임잡 배경 원화 공고 세 건 기준,<br>하는 일과 연습 여섯 단계를 정리했어요.</p>
"""

# 2 하는 일 — 순서 아님
B2 = f"""
<h1 style="margin-top:48px;font-size:88px">배경 원화가는<br>공간을 설계해요.</h1>
{submit("무드 컨셉", "씬 전체 분위기 설정.<br>레벨 제작에 쓰여요")}
{submit("프랍 컨셉", "소품 디자인과 제작용 원화.<br>3D 배경 제작에 쓰여요", True)}
{submit("일러스트", "그래픽 컨셉을 보여 주는 그림")}
<p class="body" style="margin-top:44px">그림 한 장이 결과물이 아니에요.<br>3D 배경 모델러가 보고 만들 수 있게<br>넘기는 그림이에요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 NC 「AION2」 배경 컨셉 아티스트 공고 담당 업무(2026.09.28 등록, 11.10 확인)</p>
"""

# 3 캐릭터 원화와 차이 — 순서 아님
B3 = f"""
<h1 style="margin-top:48px;font-size:88px">캐릭터 원화와<br>기초가 달라요.</h1>
{submit("그리는 것", "인물·의상이 아니라<br>공간·건물·소품")}
{submit("기초", "인체·실루엣이 아니라<br>투시·조명·스케일", True)}
{submit("넘기는 곳", "3D 배경 모델러와<br>레벨 제작")}
<p class="body" style="margin-top:44px">배경은 여러 사람이 나눠 그려도<br>한 세계처럼 보여야 해요.<br>그래서 내 화풍보다 프로젝트 화풍이 먼저예요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 시프트업·NC 배경 원화 공고 자격 요건(2026.11.10 확인)</p>
"""

# 4 연습 여섯 단계 — 실제 순서이므로 번호
B4 = f"""
<h1 style="margin-top:48px;font-size:88px">연습은 여섯 단계예요.</h1>
{step(1, "투시", "1·2·3점 투시로 상자와 건물. 눈높이 선부터")}
{step(2, "명암·조명", "광원 하나, 흑백 서너 단계로 덩어리 나누기")}
{step(3, "소품", "문·가로등을 앞·옆에서. 사람 실루엣으로 크기 표시")}
{step(4, "썸네일 여러 장", "한 공간을 흑백 스케치 여섯 장 이상으로", True)}
{step(5, "키 아트 한 장", "고른 안을 분위기와 조명이 보이는 큰 그림으로")}
{step(6, "설정 시트", "소품과 건물 조각의 형태·재질·크기 정리")}
"""

# 5 공고가 본 것 — 핵심 한 줄 오렌지 선
B5 = f"""
<h1 style="margin-top:48px;font-size:88px">공고 세 건,<br>전부 포트폴리오 필수.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">3D 이해는 세 건 모두 우대,<br>화풍은 회사마다 반대였어요.</div>
</div>
<p class="body" style="margin-top:48px">빅게임스튜디오는 2D 애니풍,<br>NC는 실사풍 컨셉을 찾았어요.<br>지원할 프로젝트 화풍부터 정해요.</p>
<p class="body" style="margin-top:36px">포트폴리오는 키 아트 한 장에<br>썸네일 과정, 프랍 시트, 스케일 표시를 붙여요.<br>완성작보다 설계 과정이 보여야 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 시프트업(2026.09.10)·빅게임스튜디오(06.22)·NC(09.28) 공고 (11.10 확인)<br>포트폴리오 구성은 공고 문구에서 끌어낸 제안이에요. 지원 전에 공고 원문을 확인하세요.</p>
"""

# 6 상담
B6 = f"""
<h1 style="margin-top:60px;font-size:92px">배경만 넣으면<br>그림이 무너진다면?</h1>
<p class="lead" style="margin-top:44px">지금 그린 그림을 같이 보고<br>투시부터 다시 잡을지 정해요.</p>
<p class="body" style="margin-top:40px">대전점 게임그래픽 과정에서 배울 수 있어요.<br>과정 구성은 상담에서 확인해요.<br>국비는 상담 → 과정 확인 → 카드 신청 순서예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 16 첫 게임, 한 판만 끝내요 (2026-11-12, posts/2026-11-09_게임-만들기-처음-시작) ----------
F_CHIP, F_SERIES = "진로", "첫 게임, 한 판만 끝내요"

# 1 표지 — 거대한 '한 판'
F1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">엔진 깔고 석 달째 캐릭터만 움직인다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">한 판</span>
</div>
<h1 style="margin-top:90px;font-size:84px">첫 게임은<br>한 판만 <span class="mark">끝내요</span>.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">크기, 도구, 순서, 올리는 곳을<br>공식 안내 기준으로 정리했어요.</p>
"""

# 2 크기 — 순서 아님
F2 = f"""
<h1 style="margin-top:48px;font-size:88px">첫 게임 크기는<br>이만큼이에요.</h1>
{submit("한 화면", "스크롤 없는 맵 하나")}
{submit("한 조작", "이동 하나나 버튼 하나", True)}
{submit("한 목표", "점수나 생존 시간")}
<p class="body" style="margin-top:44px">기간은 2~4주를 넘기지 않아요.<br>RPG가 하고 싶다면<br>턴제 전투 한 판만 떼어 와요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">글로벌 게임 잼도 48시간 안에 게임 하나를 끝내요.</p>
"""

# 3 도구 — 순서 아님
F3 = f"""
<h1 style="margin-top:48px;font-size:88px">코딩을 못해도<br>도구는 있어요.</h1>
{submit("GDevelop", "이벤트 블록으로 만들어요.<br>무료 플랜이 있어요")}
{submit("블루프린트", "언리얼에 들어 있어요.<br>노드를 이어서 만들어요", True)}
{submit("비주얼<br>스크립팅", "유니티에 들어 있어요.<br>퍼스널은 무료예요")}
<p class="body" style="margin-top:44px">도구는 기능보다<br>내 장르 튜토리얼이 공식 문서에 있는지<br>보고 골라요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: GDevelop·언리얼 엔진·유니티 공식 안내(2026.11.09 확인)</p>
"""

# 4 완성 여섯 단계 — 실제 순서이므로 번호 (6단계라 하단 문구 없음)
F4 = f"""
<h1 style="margin-top:48px;font-size:88px">완성은 여섯 단계예요.</h1>
{step(1, "핵심 동작 하나", "움직이고 부딪히면 끝. 그래픽은 네모여도 돼요")}
{step(2, "한 판 끝내기", "30초~1분 뒤 이기거나 지게. 여기까지가 게임", True)}
{step(3, "시작·끝 화면과 점수", "제목, 시작 버튼, 결과와 다시 하기")}
{step(4, "소리·효과", "효과음 두세 개와 배경음 하나. 라이선스 확인")}
{step(5, "세 명에게 시켜 보기", "막히는 곳만 고쳐요. 새 기능은 안 넣어요")}
{step(6, "빌드", "다른 컴퓨터에서 켜지는지 확인")}
"""

# 5 올리는 곳 — 핵심 한 줄 오렌지 선
F5 = f"""
<h1 style="margin-top:48px;font-size:88px">올리는 곳은<br>itch.io부터.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">itch.io는 무료,<br>가격도 내가 정해요.</div>
</div>
<p class="body" style="margin-top:48px">구글 플레이는 등록비 25달러 1회,<br>애플은 연 99달러,<br>스팀은 게임당 100달러예요.</p>
<p class="body" style="margin-top:36px">구글 플레이 개인 계정은<br>테스터 12명이 14일 연속 참여해야<br>정식 출시를 신청할 수 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: itch.io 제작자 문서·구글 플레이 콘솔 고객센터·<br>애플 개발자 프로그램·스팀웍스 문서(2026.11.09 확인)</p>
"""

# 6 상담
F6 = f"""
<h1 style="margin-top:60px;font-size:92px">캐릭터만 움직이고<br>멈춰 있다면?</h1>
<p class="lead" style="margin-top:44px">지금 만든 걸 같이 보고<br>한 판으로 줄일 범위를 정해요.</p>
<p class="body" style="margin-top:40px">끝낸 게임 하나가 입시·취업 포트폴리오의 시작이에요.<br>대전점 게임프로그래밍(유니티·언리얼) 과정에서 배울 수 있어요.<br>국비는 상담 → 과정 확인 → 카드 신청 순서예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 17 게임 자격증, 따야 할까요? (2026-11-13, posts/2026-11-11_게임-자격증) ----------
L_CHIP, L_SERIES = "취업", "게임 자격증, 따야 할까요?"

# 1 표지 — 거대한 '자격증'
L1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임회사 가려면 자격증부터?</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">자격증</span>
</div>
<h1 style="margin-top:90px;font-size:84px">공고는 <span class="mark">포트폴리오</span>를<br>먼저 봤어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">종목, 일정, 합격률, 쓸모를<br>공식 누리집 기준으로 정리했어요.</p>
"""

# 2 종목 셋 — 순서 아님
L2 = f"""
<h1 style="margin-top:48px;font-size:88px">게임 자격증은<br>세 종목이에요.</h1>
{submit("기획", "게임기획전문가")}
{submit("그래픽", "게임그래픽전문가", True)}
{submit("프로그래밍", "게임프로그래밍전문가")}
<p class="body" style="margin-top:52px">한국콘텐츠진흥원이 시행하는<br>국가기술자격이에요.</p>
<p class="body" style="margin-top:36px">필기는 누구나 볼 수 있고<br>실기는 필기 합격 뒤 2년 안에 봐요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임국가기술자격검정 누리집(2026.11.11 확인)</p>
"""

# 3 일정 — 한 해에 한 번
L3 = f"""
<h1 style="margin-top:48px;font-size:88px">시험은 한 해에<br>한 번이에요.</h1>
{submit("필기", "2026년 5월 16일<br>접수는 4월 8~17일", True)}
{submit("실기", "2026년 9월 12일<br>접수는 8월 5~14일")}
<p class="body" style="margin-top:52px">2027년 일정은 아직 공고 전이에요.<br>필기를 놓치면 1년을 기다려야 해요.<br>3월 말부터 공지사항을 확인하세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">2026년 시험 지역은 서울·대전·광주·부산·제주였어요.<br>2027년 공고 여부는 2026.11.13 확인</p>
"""

# 4 합격률 — 2025년
L4 = f"""
<h1 style="margin-top:48px;font-size:88px">2025년<br>합격률이에요.</h1>
{submit("기획", "필기 86.15%<br>실기 66.05%")}
{submit("그래픽", "필기 92.30%<br>실기 44.13%", True)}
{submit("프로그래밍", "필기 82.25%<br>실기 100%")}
<p class="body" style="margin-top:48px">프로그래밍 실기는 응시자가 35명이었어요.<br>응시자가 적어서 합격률이<br>해마다 크게 흔들려요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임국가기술자격검정 누리집 종목별 검정 현황(2025년)</p>
"""

# 5 쓸모 — 핵심 한 줄 오렌지 선
L5 = f"""
<h1 style="margin-top:48px;font-size:88px">채용 공고는<br>뭘 봤을까요?</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">공고 세 건에<br>자격증 이름은 없었어요.</div>
</div>
<p class="body" style="margin-top:48px">2026년 6~10월 게임잡 공고<br>세 건을 열어 봤어요.<br>두 건은 포트폴리오를 받았어요.</p>
<p class="body" style="margin-top:36px">자격증의 공식 우대는<br>학점은행제 20학점,<br>병역특례업체 지원 가산점 10점이에요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 게임잡 채용 공고 3건(2026년 6~10월 등록),<br>게임국가기술자격검정 누리집 자격정보</p>
"""

# 6 상담
L6 = f"""
<h1 style="margin-top:60px;font-size:92px">자격증부터 딸지<br>작품부터 만들지?</h1>
<p class="lead" style="margin-top:44px">목표 직군과 지금까지 만든 걸<br>같이 보고 순서를 정해요.</p>
<p class="body" style="margin-top:40px">대전점에는 게임기획·게임그래픽·게임프로그래밍 과정이 있어요.<br>국비는 상담 → 과정 확인 → 카드 신청 순서예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 18 게임 그래픽 디자이너, 갈래부터 (2026-11-14, posts/2026-10-31_게임-그래픽-디자이너-되는-법) ----------
D_CHIP, D_SERIES = "진로", "게임 그래픽 디자이너, 갈래부터"

# 1 표지 — 거대한 '5갈래'
D1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임 그래픽 디자이너가 되고 싶다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">5갈래</span>
</div>
<h1 style="margin-top:90px;font-size:84px">툴보다 <span class="mark">갈래</span>부터<br>정해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">하는 일, 고르는 법, 가는 길을<br>채용 공고 기준으로 정리했어요.</p>
"""

# 2 다섯 갈래 — 순서 아님
D2 = f"""
<h1 style="margin-top:48px;font-size:88px">하는 일이<br>다섯으로 나뉘어요.</h1>
{submit("2D 원화", "캐릭터·배경 설정 그림")}
{submit("3D 모델링", "입체와 질감", True)}
{submit("애니메이션", "뼈대와 움직임")}
{submit("이펙트", "스킬·폭발 연출")}
{submit("UI", "메뉴·버튼·화면 배치")}
<p class="body" style="margin-top:48px">채용 공고도 이 단위로 나눠 뽑아요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 2026년 10월 게임 채용 공고의 모집 분야</p>
"""

# 3 고르는 순서 — 실제 순서이므로 번호
D3 = f"""
<h1 style="margin-top:48px;font-size:88px">갈래는 이렇게<br>골라요.</h1>
{step(1, "게임 한 장면을 멈춰요", "눈에 먼저 들어오는 걸 적어요", True)}
{step(2, "첫 툴을 2주 써 봐요", "클립스튜디오 체험판, 블렌더, 유니티, 피그마")}
{step(3, "더 만들고 싶으면 정해요", "지겨우면 옆 갈래로 옮겨 다시 2주")}
<p class="body" style="margin-top:56px">학과 이름이나 과정 이름으로<br>먼저 고르면 순서가 뒤집혀요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">학과에 들어가도 안에서 다시 갈래를 정해야 해요.</p>
"""

# 4 공통 기초 — 핵심 한 줄 오렌지 선
D4 = f"""
<h1 style="margin-top:48px;font-size:88px">공통 기초는<br>드로잉이에요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">툴은 갈래를 정한 뒤<br>하나부터 배워요.</div>
</div>
<p class="body" style="margin-top:48px">형태, 명암, 색, 인체 비례는<br>3D·이펙트·UI에서도 그대로 써요.</p>
<p class="body" style="margin-top:36px">3D는 3ds Max로 형태를 잡고<br>지브러쉬로 세부를 조각하고<br>서브스턴스 페인터로 질감을 입혀요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">채용 공고의 툴 요건에는 3ds Max가 자주 보였어요(2026년 10월 확인).</p>
"""

# 5 가는 길 둘 — 순서 아님
D5 = f"""
<h1 style="margin-top:48px;font-size:88px">가는 길은<br>둘이에요.</h1>
{submit("고등학생", "포트폴리오·면접 전형<br>청강대 그래픽 분야는<br>창작물과 제작 과정을 내요", True)}
{submit("성인", "국비 게임그래픽 과정<br>상담 → 과정 확인 → 카드 신청")}
<p class="body" style="margin-top:52px">신입 공고는 갈래별로 뽑고<br>포트폴리오를 받아요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: ZDNet Korea 2026.09.09(청강대 2027학년도),<br>2026년 10월 게임 채용 공고</p>
"""

# 6 상담
D6 = f"""
<h1 style="margin-top:60px;font-size:92px">2D인지 3D인지<br>모르겠다면?</h1>
<p class="lead" style="margin-top:44px">그린 그림이나 만든 걸 같이 보고<br>갈래와 첫 툴을 정해요.</p>
<p class="body" style="margin-top:40px">고등학생은 지원할 수 있는 전형까지,<br>성인은 국비 과정 대상 여부까지 봐 드려요.<br>수시 2차 원서접수는 11월 25일까지예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 19 게임학과 정시, 기다려도 될까요? (2026-11-15, posts/2026-11-14_게임학과-정시-면접전형) ----------
Z_CHIP, Z_SERIES = "입시", "게임학과 정시, 기다려도 될까요?"

# 1 표지 — 거대한 '17명'
Z1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">세 학교 게임 전공이 정시에 뽑는 인원</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">17명</span>
</div>
<h1 style="margin-top:90px;font-size:84px">면접전형은<br><span class="mark">정시에 없어요.</span></h1>
<p class="lead" style="margin-top:34px;color:{MIST}">청강대·계원예대·한국영상대<br>2027학년도 모집요강을 열어 봤어요.</p>
"""

# 2 정시 모집 — 순서 아님
Z2 = f"""
<h1 style="margin-top:48px;font-size:88px">정시는 성적과<br>실기로 뽑아요.</h1>
{submit("청강대", "학생부교과 3명<br>학생부 100%")}
{submit("계원예대", "수능위주 3명, 실기위주 10명<br>실기는 소묘", True)}
{submit("한국영상대", "학생부 1명")}
<p class="body" style="margin-top:48px">작품을 내는 전형은 없어요.<br>정시 면접전형은 웹툰·만화 전공에 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 세 학교 2027학년도 모집요강(게임 전공, 정원 내)</p>
"""

# 3 수시 2차 모집 — 순서 아님
Z3 = f"""
<h1 style="margin-top:48px;font-size:88px">면접전형은<br>수시 2차에 있어요.</h1>
{submit("청강대", "면접전형 50명<br>면접 100%, 포트폴리오 필수", True)}
{submit("계원예대", "비교과전형 38명<br>면접 100%")}
{submit("한국영상대", "면접전형 5명<br>면접 60% + 학생부 40%")}
<p class="body" style="margin-top:48px">합치면 93명이에요.<br>정시 17명과 나란히 놓아 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 세 학교 2027학년도 모집요강(게임 전공, 정원 내)</p>
"""

# 4 마감 — 핵심 한 줄 오렌지 선
Z4 = f"""
<h1 style="margin-top:48px;font-size:88px">접수는<br>11월 25일까지예요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">새로 만들 시간은 없어요.<br>있는 작품을 묶어요.</div>
</div>
<p class="body" style="margin-top:48px">세 학교는 겹쳐 쓸 수 있어요.<br>전문대 수시는 6회 제한에 안 들어가요.</p>
<p class="body" style="margin-top:36px">수시에 합격하면 등록을 안 해도<br>정시에는 지원할 수 없어요.<br>가고 싶은 순서부터 정하세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">계원예대는 18시, 한국영상대는 20시에 접수를 닫아요.</p>
"""

# 5 할 일 — 실제 순서이므로 번호
Z5 = f"""
<h1 style="margin-top:48px;font-size:88px">마감 전에<br>이 순서로 해요.</h1>
{step(1, "학교와 전형을 정해요", "한 학교 안에서는 한 번만 쓸 수 있어요", True)}
{step(2, "작품에 과정을 붙여요", "청강대 그래픽은 단계별 이미지가 필수")}
{step(3, "접수하고 올려요", "청강대는 30MB 안쪽, 마감 전 다시 올릴 수 있어요")}
{step(4, "면접에서 할 말을 정리해요", "청강대 15분 안팎, 한국영상대 10분 안팎")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 청강문화산업대·한국영상대 2027학년도 모집요강</p>
"""

# 6 상담
Z6 = f"""
<h1 style="margin-top:60px;font-size:92px">정시로 쓸지<br>고민 중이라면?</h1>
<p class="lead" style="margin-top:44px">성적표와 작품을 같이 보고<br>쓸 수 있는 전형을 정리해요.</p>
<p class="body" style="margin-top:40px">수시 2차 뒤에 남는 길도 봐 드려요.<br>정시 접수는 2027년 1월 4일~20일,<br>자율모집은 2월 27일까지예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 20 유니티, 돈 내고 써야 할까요? (2026-11-16, posts/2026-11-13_유니티-입문) ----------
Y_CHIP, Y_SERIES = "개발", "유니티, 돈 내고 써야 할까요?"

# 1 표지 — 거대한 '0원'
Y1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">유니티로 첫 게임을 만들고 싶다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">0원</span>
</div>
<h1 style="margin-top:90px;font-size:84px">개인은 <span class="mark">무료</span>로<br>시작해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">무료 조건, PC 사양, 시작 순서를<br>유니티 공식 문서로 확인했어요.</p>
"""

# 2 무료 조건 — 순서 아님
Y2 = f"""
<h1 style="margin-top:48px;font-size:88px">무료 조건은<br>20만 달러 미만.</h1>
{submit("Personal", "매출·자금 20만 달러 미만<br>무료", True)}
{submit("Pro", "20만 달러를 넘는 사업체<br>유료 구독")}
{submit("Enterprise", "연 매출 2,500만 달러 초과<br>별도 견적")}
<p class="body" style="margin-top:48px">지난 12개월 매출과 조달 자금이 기준이에요.<br>공부하는 단계에서는 닿지 않는 금액이에요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity 플랜·가격 안내(2026년 11월 13일 확인). 조건은 바뀔 수 있어요.</p>
"""

# 3 PC 사양 — 순서 아님
Y3 = f"""
<h1 style="margin-top:48px;font-size:88px">메모리 8GB면<br>시작할 수 있어요.</h1>
{submit("메모리", "8GB 이상 권장", True)}
{submit("윈도우", "윈도우 10 버전 21H1 이상")}
{submit("맥", "macOS 13 벤투라 이상<br>애플 실리콘 M1 이상")}
<p class="body" style="margin-top:48px">프로젝트가 크고 복잡할수록<br>메모리가 더 필요해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity 6.6 매뉴얼 System requirements(에디터 항목)</p>
"""

# 4 시작 5단계 — 실제 순서이므로 번호
Y4 = f"""
<h1 style="margin-top:48px;font-size:88px">이 순서로 시작해요.</h1>
{step(1, "Unity Hub를 깔아요", "따라 할 강의와 같은 버전의 에디터를 받아요")}
{step(2, "에디터 창을 익혀요", "Scene, Game, Hierarchy, Inspector, Project")}
{step(3, "오브젝트에 컴포넌트를 붙여요", "유니티의 뼈대예요", True)}
{step(4, "C# 스크립트를 써요", "Start는 한 번, Update는 매 프레임 불려요")}
{step(5, "작은 게임 하나를 끝내요", "시작 화면부터 게임 오버까지 만들고 빌드해요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity 6.6 매뉴얼(시작하기·게임 오브젝트·에디터 창)</p>
"""

# 5 C# 수준 — 핵심 한 줄 오렌지 선
Y5 = f"""
<h1 style="margin-top:48px;font-size:88px">C#은 다섯 가지면<br>첫 게임이 돼요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">문법책을 끝내고<br>시작할 필요는 없어요.</div>
</div>
<p class="body" style="margin-top:48px">변수, 조건문, 반복문, 함수, 클래스.<br>나머지는 만들다가 필요할 때 익혀요.</p>
<p class="body" style="margin-top:36px">입문 강의는 Unity Learn의<br>Unity Essentials부터 봐요.<br>2주 분량이고 영어·스페인어로 제공돼요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: Unity Learn, Unity Essentials 과정 안내(2026년 11월 13일 확인)</p>
"""

# 6 상담
Y6 = f"""
<h1 style="margin-top:60px;font-size:92px">빈 프로젝트에서<br>막혔다면?</h1>
<p class="lead" style="margin-top:44px">만들던 걸 같이 보고<br>다음에 할 걸 정해요.</p>
<p class="body" style="margin-top:40px">취미로 작은 게임을 만든다면 독학으로 충분해요.<br>기한 안에 취업 포트폴리오를 끝내야 하면<br>코드를 봐 줄 사람이 있는 쪽이 빨라요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 21 3ds Max, 비싼데 어떻게 시작해요? (2026-11-17, posts/2026-11-16_3ds-Max-입문) ----------
X_CHIP, X_SERIES = "그래픽", "3ds Max, 비싼데 어떻게 시작해요?"

# 1 표지 — 거대한 '30일'
X1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">3ds Max를 배워 보고 싶다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">30일</span>
</div>
<h1 style="margin-top:90px;font-size:84px">체험판은 <span class="mark">무료</span>로<br>써 볼 수 있어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">가격, PC 사양, 시작 순서를<br>오토데스크 공식 안내로 확인했어요.</p>
"""

# 2 쓰는 길 셋 — 순서 아님
X2 = f"""
<h1 style="margin-top:48px;font-size:88px">쓰는 길은<br>세 가지예요.</h1>
{submit("체험판", "30일 무료<br>최신 버전 전체 기능", True)}
{submit("교육 플랜", "자격이 확인된 학생·교사<br>1년 무료, 매년 갱신")}
{submit("구독", "월 324,500원<br>연 2,559,700원")}
<p class="body" style="margin-top:48px">체험판 기간은 늘릴 수 없어요.<br>교육 플랜은 교육 목적으로만 써요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 오토데스크 한국 사이트(2026년 11월 16일 확인). 가격과 조건은 바뀔 수 있어요.</p>
"""

# 3 PC 사양 — 순서 아님
X3 = f"""
<h1 style="margin-top:48px;font-size:88px">윈도우 11에서<br>돌아가요.</h1>
{submit("운영체제", "윈도우 11", True)}
{submit("메모리", "최소 4GB<br>권장 8GB 이상")}
{submit("설치 공간", "9GB")}
<p class="body" style="margin-top:48px">요구 사양에 적힌 운영체제는 윈도우뿐이에요.<br>맥북만 있다면 윈도우 PC가 필요해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 오토데스크 3ds Max 2027 System requirements(2026.3.25 자)</p>
"""

# 4 시작 5단계 — 실제 순서이므로 번호
X4 = f"""
<h1 style="margin-top:48px;font-size:88px">이 순서로 시작해요.</h1>
{step(1, "화면을 익혀요", "뷰포트에서 보고 커맨드 패널에서 만들어요")}
{step(2, "상자를 Editable Poly로 바꿔요", "점·선·면을 직접 만지는 단계예요", True)}
{step(3, "모디파이어를 올려요", "스택은 아래에서 위로 읽어요")}
{step(4, "Unwrap UVW로 UV를 펴요", "텍스처를 입힐 자리를 만들어요")}
{step(5, "FBX로 엔진에 넣어요", "유니티나 언리얼에서 크기와 방향을 봐요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 3ds Max 2027 도움말(2026년 11월 16일 확인)</p>
"""

# 5 다른 툴 — 핵심 한 줄 오렌지 선
X5 = f"""
<h1 style="margin-top:48px;font-size:88px">셋을 한꺼번에<br>시작하지 마세요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">첫 작품은<br>소품 하나로 끝까지.</div>
</div>
<p class="body" style="margin-top:48px">3ds Max는 형태와 면 정리, UV를 맡아요.<br>지브러쉬는 주름과 흠집 같은 세부 조각,<br>서브스턴스 페인터는 색과 질감이에요.</p>
<p class="body" style="margin-top:36px">첫 소품은 3ds Max와 서브스턴스 페인터로,<br>지브러쉬는 두 번째 작품에서 더해도 돼요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">역할 구분은 블로그 「게임 3D 모델링 입문」 글을 따랐어요.</p>
"""

# 6 상담
X6 = f"""
<h1 style="margin-top:60px;font-size:92px">체험판 30일,<br>어떻게 쓸까요?</h1>
<p class="lead" style="margin-top:44px">만들어 본 걸 같이 보고<br>첫 작품과 순서를 정해요.</p>
<p class="body" style="margin-top:40px">대전점 게임그래픽 수업의 3D는<br>3ds Max, 지브러쉬, 서브스턴스 페인터가 중심이에요.<br>국비는 상담 → 과정 확인 → 카드 신청 순서예요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 22 고2 겨울방학, 포트폴리오 시작 (2026-11-18, 새 주제 기준: 상담할 이유가 생기는 주제) ----------
# 근거: 전문대교협 2028학년도 전문대학 입학전형 기본사항 보도(대학저널 2025.09.11·한국교육신문 2025.09.12 — 수시 1차 원서접수 2027.9.20 시작),
# 청강대 게임콘텐츠스쿨 2027학년도 면접전형(면접 100%, 포트폴리오 필수, 분야별 제출물)·계원예대 게임미디어과 면접 100%(기존 카드 02·05·19 확인분).
# 기억 요소 = 거대한 글자 '열 달'(2026-11-18 기준 접수 시작까지). 툴·가격 정보 없음.
W_CHIP, W_SERIES = "입시", "고2 겨울방학, 포트폴리오 시작"

# 1 표지 — 거대한 '열 달'
W1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">지금 고2라면 수시 1차 접수까지</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:220px;line-height:.95;font-weight:800;letter-spacing:-6px;margin-left:-6px">열 달</span>
</div>
<h1 style="margin-top:90px;font-size:84px">포트폴리오는<br><span class="mark">겨울방학</span>에 시작해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">성적이 낮아도 가는 면접전형,<br>방학에 할 일을 순서대로 적었어요.</p>
"""

# 2 면접전형 — 순서 아님
W2 = f"""
<h1 style="margin-top:48px;font-size:88px">면접전형은<br>내신을 안 봐요.</h1>
{submit("청강대", "게임콘텐츠스쿨 면접전형<br>면접 100%, 포트폴리오 필수", True)}
{submit("계원예대", "게임미디어과<br>면접 100%")}
<p class="body" style="margin-top:48px">성적이 낮아도 작품과 면접으로 평가받아요.<br>그래서 낼 작품이 먼저 있어야 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">2027학년도 모집요강 기준. 2028학년도는 요강이 나오면 다시 확인하세요.</p>
"""

# 3 분야별 제출물 — 순서 아님
W3 = f"""
<h1 style="margin-top:48px;font-size:88px">분야부터<br>정해야 해요.</h1>
{submit("기획", "창작기획서")}
{submit("그래픽", "창작물과 제작 과정", True)}
{submit("프로그래밍", "핵심 소스 코드와<br>기술명세서")}
<p class="body" style="margin-top:48px">분야마다 내는 게 달라요.<br>분야가 안 정해지면 첫 작품도 못 정해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">청강대 게임콘텐츠스쿨 2027학년도 면접전형 기준</p>
"""

# 4 겨울방학 순서 — 실제 순서이므로 번호
W4 = f"""
<h1 style="margin-top:48px;font-size:88px">겨울방학엔<br>이 순서로 해요.</h1>
{step(1, "분야를 정해요", "기획, 그래픽, 프로그래밍 중 하나", True)}
{step(2, "기초를 잡아요", "그래픽은 크로키와 인체, 프로그래밍은 엔진 기초,<br>기획은 좋아하는 게임 분석")}
{step(3, "작품 하나를 끝까지 만들어요", "작게 잡아야 방학 안에 끝나요")}
{step(4, "만든 과정을 남겨요", "스케치, 중간 저장본, 고친 이유")}
"""

# 5 일정 — 핵심 한 줄 오렌지 선
W5 = f"""
<h1 style="margin-top:48px;font-size:88px">접수는 내년<br>9월 20일부터예요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">방학엔 첫 작품,<br>학기 중엔 고치기.</div>
</div>
<p class="body" style="margin-top:48px">3학년 학기 중에는 방학만큼 시간이 안 나요.<br>방학에 만든 걸 고치면서 두 번째를 준비해요.</p>
<p class="body" style="margin-top:36px">여름방학은 마무리와 면접 연습에 써요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">전문대 수시 1차 원서접수 2027년 9월 20일 시작<br>출처: 전문대교협 2028학년도 입학전형 기본사항(2025년 9월 보도)</p>
"""

# 6 상담
W6 = f"""
<h1 style="margin-top:60px;font-size:92px">고2인데 뭐부터<br>해야 할까요?</h1>
<p class="lead" style="margin-top:44px">그려 둔 그림이나 만들던 걸 같이 보고<br>분야와 방학 계획을 정해요.</p>
<p class="body" style="margin-top:40px">아직 만든 게 없어도 괜찮아요.<br>성적표를 같이 보면<br>쓸 수 있는 전형 범위도 나와요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 23 국비 수업, 카드보다 상담 먼저 (2026-11-19, posts/2026-11-12_대전-국비지원-내일배움카드) ----------
# 근거: 고용24 국민내일배움카드 제도 안내(2026.7.27 수정본, 2026-11-12 확인) + brand/profile.md(대전점 국비 3과정, 입과 전 상담+간단한 실기,
# 안내 순서 상담 → 과정 확인 → 카드 신청). 기억 요소 = 거대한 글자 '상담 먼저'. 한도·금액이 주인공인 03과 달리 '순서'만 다룬다. 훈련비·자부담 금액 없음.
V_CHIP, V_SERIES = "국비", "국비 수업, 카드보다 상담 먼저"

# 1 표지 — 거대한 '상담 먼저'
V1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">내일배움카드로 배우고 싶다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:190px;line-height:1;font-weight:800;letter-spacing:-6px;margin-left:-6px">상담 먼저</span>
</div>
<h1 style="margin-top:90px;font-size:84px">카드는<br><span class="mark">맨 마지막</span>에 만들어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">카드부터 만들어 오면<br>과정에 따라 입과가 안 될 수 있어요.</p>
"""

# 2 이유 — 핵심 한 줄 오렌지 선
V2 = f"""
<h1 style="margin-top:48px;font-size:88px">카드가 있어도<br>바로 수업은 아니에요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">과정마다 입과 전에<br>확인하는 절차가 있어요.</div>
</div>
<p class="body" style="margin-top:48px">카드는 고용24에 올라간 과정에서만 결제돼요.<br>한 학원 안에서도 되는 반과 안 되는 반이 갈려요.</p>
<p class="body" style="margin-top:36px">대전점 국비 과정은 들어오기 전에<br>상담과 간단한 실기로 기초를 봐요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 고용24 국민내일배움카드 제도 안내(2026년 7월 27일 수정본)</p>
"""

# 3 순서 — 실제 순서이므로 번호
V3 = f"""
<h1 style="margin-top:48px;font-size:88px">이 순서로 가요.</h1>
{step(1, "학원 상담", "과정 구성과 입과 전 확인 절차를 들어요", True)}
{step(2, "고용24에서 과정 확인", "과정명으로 찾아 훈련기간과 본인부담액을 봐요")}
{step(3, "내일배움카드 신청", "고용24 온라인이나 고용센터에서 해요")}
<p class="body" style="margin-top:56px">일을 쉬는 중이면 구직 신청이 돼 있어야<br>카드 신청이 넘어가요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">140시간 이상 과정은 수강 신청 전에 훈련 진단·상담도 받아요.</p>
"""

# 4 상담 때 먼저 말할 것 — 순서 아님
V4 = f"""
<h1 style="margin-top:48px;font-size:88px">상담 때 먼저<br>말해 주세요.</h1>
{submit("실업급여", "받는 동안에는<br>훈련장려금이 안 나와요", True)}
{submit("국민취업<br>지원제도", "참여 유형에 따라<br>자부담 비율이 달라져요")}
{submit("옛 카드", "만든 지 5년이 넘었으면<br>다시 발급받아야 해요")}
<p class="body" style="margin-top:48px">과정에 따라 입과가 안 될 수도 있어요.<br>고용센터 담당자와 같이 확인하는 게 정확해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">출처: 고용24 국민내일배움카드 제도 안내(2026년 7월 27일 수정본)</p>
"""

# 5 대전점 국비 과정 — 순서 아님
V5 = f"""
<h1 style="margin-top:48px;font-size:88px">대전점 국비 과정은<br>세 가지예요.</h1>
{course("게임그래픽", "국민내일배움카드 과정")}
{course("웹툰", "국민내일배움카드 과정")}
{course("게임프로그래밍(유니티)", "국가기간·전략산업직종훈련", True)}
<p class="body" style="margin-top:auto;padding-bottom:40px">훈련비와 자부담은 사람마다 달라요.<br>고용24에서 과정명으로 확인하세요.</p>
"""

# 6 상담
V6 = f"""
<h1 style="margin-top:60px;font-size:92px">국비로 배우고<br>싶다면?</h1>
<p class="lead" style="margin-top:44px">배우고 싶은 과정만 알려 주세요.<br>국비가 되는지부터 안내해 드려요.</p>
<p class="body" style="margin-top:40px">입과 전에 뭘 확인하는지도 같이 알려 드려요.<br>카드 신청은 그다음이에요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 24 일러스트 학원, 목적부터 (2026-11-20, posts/2026-11-19_일러스트-학원-고르는-법) ----------
# 근거: 위 글(검색어 '일러스트레이터 학원'의 두 뜻, 목적별 네 종류 = 작성자 분류, 상담 질문 여섯 가지 = 작성자 조언, 대전점은 포트폴리오 과정 쪽).
# 기억 요소 = 거대한 글자 '목적부터'. 학원비·교습비·조회처 없음(2026-11-19 원칙). 과정은 이름 수준만.
N_CHIP, N_SERIES = "진로", "일러스트 학원, 목적부터"


def nq(text, hot=False):
    return f"""
<p style="margin-top:30px;font-size:50px;font-weight:700;letter-spacing:-1.5px;line-height:1.2;color:{ORANGE if hot else NAVY}">{text}</p>"""


# 1 표지 — 거대한 '목적부터'
N1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">일러스트 학원을 찾는 중이라면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:1;font-weight:800;letter-spacing:-6px;margin-left:-6px">목적부터</span>
</div>
<h1 style="margin-top:90px;font-size:84px">이름은 같아도<br><span class="mark">배우는 게</span> 달라요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">어디가 좋은지는<br>뭘 하려고 배우는지에 따라 달라져요.</p>
"""

# 2 검색어의 두 뜻 — 핵심 한 줄 오렌지 선
N2 = f"""
<h1 style="margin-top:48px;font-size:84px">'일러스트레이터 학원'은<br>뜻이 두 가지예요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">프로그램을 배우는 곳,<br>그림을 배우는 곳.</div>
</div>
<p class="body" style="margin-top:48px">프로그램 수업에서는 로고와 아이콘을 만드는<br>도구 사용법을 배워요.</p>
<p class="body" style="margin-top:36px">그림 수업에서는 형태와 인체, 색을 배워요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">전화로는 이렇게 물어보세요. "프로그램을 배워요, 그림을 배워요?"</p>
"""

# 3 네 종류 — 순서 아님
N3 = f"""
<h1 style="margin-top:48px;font-size:88px">학원은 네 종류로<br>갈려요.</h1>
{submit("프로그램<br>교육", "일러스트레이터·포토샵 사용법<br>디자인 실무와 자격증이 목적이에요")}
{submit("취미<br>드로잉", "주 1~2회 가볍게 그려요<br>시간대와 거리를 봐요")}
{submit("입시 미술", "소묘·기초디자인 실기시험 준비<br>가려는 전형이 실기인지부터 봐요")}
{submit("포트폴리오<br>과정", "게임·웹툰 쪽 입시와 취업 작품<br>기초에서 작품까지 이어지는지 봐요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">법이 나눈 종류는 아니에요. 배우는 목적에 따라 묶어 봤어요.</p>
"""

# 4 상담 질문 — 순서 아님
N4 = f"""
<h1 style="margin-top:48px;font-size:88px">상담 가면<br>이걸 물어보세요.</h1>
{nq("수업이 어떤 순서로 이어져요?")}
{nq("끝나면 어떤 작품이 몇 점쯤 남아요?", True)}
{nq("그림은 누가, 얼마나 자주 봐 줘요?")}
{nq("한 반 인원과 수업 시간은요?")}
{nq("먼저 배운 수강생 작품을 볼 수 있어요?")}
{nq("지금 제 그림으로는 어디서 시작해요?")}
<p class="body" style="margin-top:auto;padding-bottom:40px">여러 학원에 똑같이 묻고 답을 적어 두세요.<br>나란히 놓으면 차이가 보여요.</p>
"""

# 5 대전점 — 순서 아님
N5 = f"""
<h1 style="margin-top:48px;font-size:88px">대전점은<br>포트폴리오 과정이에요.</h1>
{course("게임원화·일러스트", "입시와 취업에 낼 작품")}
{course("웹툰", "입시와 취업에 낼 작품")}
{course("게임 3D그래픽", "취업 포트폴리오 중심", True)}
<p class="body" style="margin-top:auto;padding-bottom:40px">일러스트레이터 사용법이나 디자인 자격증이 목적이면<br>그 과정이 있는 컴퓨터·디자인 학원이 빨라요.</p>
"""

# 6 상담
N6 = f"""
<h1 style="margin-top:60px;font-size:92px">내 그림으로<br>어디서 시작할까요?</h1>
<p class="lead" style="margin-top:44px">그려 둔 그림을 가져오세요.<br>지금 어디쯤인지 같이 봐 드려요.</p>
<p class="body" style="margin-top:40px">전화로 목적만 알려 주셔도<br>저희와 맞는지부터 말씀드려요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 25 캐릭터 일러스트, 한 장으론 모자라요 (2026-11-21, posts/2026-11-20_캐릭터-일러스트-포트폴리오) ----------
# 근거: 위 글(게임잡 캐릭터 원화 공고 3건, 2026년 8~10월 등록, 2026-11-20 원문 재열람 — 따옴표 안은 공고 문장의 일부를 그대로 옮김).
# 취미/포트폴리오 구분·막히는 세 곳·연습 네 단계는 작성자 조언이라 장마다 밝힌다. 기억 요소 = 거대한 글자 '한 장'. 회사명·학원비·과정 상세 없음.
H_CHIP, H_SERIES = "취업", "캐릭터 일러스트, 한 장으론 모자라요"

# 1 표지 — 거대한 '한 장'
H1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">캐릭터 일러스트를 혼자 그리고 있다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:260px;line-height:1;font-weight:800;letter-spacing:-8px;margin-left:-8px">한 장</span>
</div>
<h1 style="margin-top:70px;font-size:84px">잘 나온 한 장으로는<br><span class="mark">모자라요.</span></h1>
<p class="lead" style="margin-top:34px;color:{MIST}">채용 공고에 적힌 문장에서<br>연습 순서를 거꾸로 잡았어요.</p>
"""

# 2 취미 그림과 포트폴리오 — 핵심 한 줄 오렌지 선
H2 = f"""
<h1 style="margin-top:48px;font-size:88px">취미 그림과<br>포트폴리오는 달라요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">같은 캐릭터를<br>다른 각도로도 그려요.</div>
</div>
<p class="body" style="margin-top:48px">취미 그림은 마음에 드는 한 장이면 충분해요.<br>자신 있는 각도만 그려도 괜찮아요.</p>
<p class="body" style="margin-top:36px">포트폴리오는 어떻게 만들었는지<br>과정도 같이 내요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 적힌 구분은 아니에요. 공고 문장을 읽고 저희가 나눠 봤어요.</p>
"""

# 3 공고 문장 — 순서 아님
H3 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에는 이렇게<br>적혀 있어요.</h1>
{submit("인체", "&quot;인체 구조와 비례에 대한 이해&quot;<br>전신과 여러 포즈로 보여 줘요", True)}
{submit("연출", "&quot;구도, 포즈, 배경 및 화면 연출&quot;<br>배경이 있는 완성작으로 보여 줘요")}
{submit("설계", "&quot;캐릭터 시트, 디자인 바리에이션&quot;<br>앞·옆·뒤와 의상 변형으로 보여 줘요")}
<p class="body" style="margin-top:48px">경력 칸이 '무관'이어도 제작 경험을 적은 곳이 있어요.<br>자격 요건까지 읽어 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">게임잡 캐릭터 원화 공고 3건(2026년 8~10월 등록). 보여 줄 그림은 저희 해석이에요.</p>
"""

# 4 혼자 그릴 때 막히는 곳 — 순서 아님
H4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 그리면<br>여기서 막혀요.</h1>
{submit("얼굴만", "전신과 옆모습, 뒷모습이<br>거의 없어요", True)}
{submit("미완성", "선화에서 멈추거나<br>배경 없이 인물만 남아요")}
{submit("못 찾음", "어색한 건 보이는데<br>어디를 고칠지 모르겠어요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 연습량을 늘리기보다<br>그리는 대상을 바꿔 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 연습 순서 — 실제 순서이므로 번호
H5 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "전신과 포즈", "앉고 뛰고 돌아보는 몸을 그려요")}
{step(2, "캐릭터 한 명의 시트", "앞·옆·뒤에 표정과 의상 변형을 붙여요")}
{step(3, "구도가 있는 한 장", "배경과 상황 안에 넣고 끝까지 완성해요")}
{step(4, "과정 남기기", "러프, 선화, 채색을 단계마다 저장해요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 공고에 있는 게 아니라 저희가 권하는 거예요.</p>
"""

# 6 상담
H6 = f"""
<h1 style="margin-top:60px;font-size:92px">그려 둔 그림,<br>그대로 가져오세요.</h1>
<p class="lead" style="margin-top:44px">잘 나온 것만 고르지 않아도 돼요.<br>없는 게 있으면 거기가 시작점이에요.</p>
<p class="body" style="margin-top:40px">전신, 같은 캐릭터 여러 장, 완성작 한 장,<br>지우지 않은 러프가 있으면 빨리 정해져요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 26 게임 프로그래머 포폴, 코드도 내요 (2026-11-24, posts/2026-11-23_게임-프로그래머-포트폴리오) ----------
# 근거: 위 글(게임잡 게임 프로그래머 공고 3건, 2026년 7~11월 등록, 2026-11-23 원문 재열람 — 따옴표 안은 공고 문장의 일부를 그대로 옮김).
# 영상/묶음 구분·혼자 만들 때 빠지는 세 가지·준비 네 단계는 작성자 조언이라 장마다 밝힌다. 기억 요소 = 거대한 글자 '코드'. 회사명·학원비·과정 상세 없음.
I_CHIP, I_SERIES = "취업", "게임 프로그래머 포폴, 코드도 내요"

# 1 표지 — 거대한 '코드'
I1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임 프로그래머 포트폴리오를 만들고 있다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:260px;line-height:1;font-weight:800;letter-spacing:-8px;margin-left:-8px">코드</span>
</div>
<h1 style="margin-top:70px;font-size:84px">공고는 영상 말고<br><span class="mark">코드를</span> 달라고 해요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">게임 프로그래머 공고 세 건에 적힌<br>제출물을 옮겨 왔어요.</p>
"""

# 2 공고 문장 — 순서 아님
I2 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에는 이렇게<br>적혀 있어요.</h1>
{submit("코드", "&quot;본인이 직접 작성한 소스코드&quot;<br>직접 쓴 코드 파일로 내요", True)}
{submit("설명", "&quot;개발 철학과 코딩 스타일&quot;<br>왜 그렇게 짰는지 문서로 적어요")}
{submit("형태", "&quot;블로그 및 클라우드 URL 주소&quot;<br>pdf 한 부나 링크 한 곳으로 묶어요")}
<p class="body" style="margin-top:48px">경력 칸이 '무관'이어도 실무 경험을 적은 곳이 있어요.<br>지원 자격까지 읽어 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">게임잡 게임 프로그래머 공고 3건(2026년 7~11월 등록). 낼 것은 저희 해석이에요.</p>
"""

# 3 영상만 낼 때 — 핵심 한 줄 오렌지 선
I3 = f"""
<h1 style="margin-top:48px;font-size:88px">영상만 내면<br>이게 안 보여요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">코드를 어떻게<br>짰는지가 안 보여요.</div>
</div>
<p class="body" style="margin-top:48px">영상은 게임이 돌아간다는 걸 보여 줘요.<br>공고가 달라는 건 직접 쓴 코드예요.</p>
<p class="body" style="margin-top:36px">영상은 빼지 말고 맨 앞에 두세요.<br>코드와 문서를 열기 전에 전체가 보여요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 적힌 구분은 아니에요. 공고 문장을 읽고 저희가 나눠 봤어요.</p>
"""

# 4 혼자 만들 때 빠지는 것 — 순서 아님
I4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 만들면<br>이게 빠져요.</h1>
{submit("내 코드", "강의 코드, 에셋 코드와<br>내가 쓴 코드가 섞여 있어요", True)}
{submit("구조", "기능이 한 파일에 몰려 있고<br>이름만 봐선 역할을 몰라요")}
{submit("이유", "돌아가긴 하는데<br>왜 그렇게 짰는지 적어 둔 게 없어요")}
<p class="body" style="margin-top:48px">앞의 둘은 혼자 정리해도 고칠 수 있어요.<br>이유는 누가 물어봐야 드러나요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
I5 = f"""
<h1 style="margin-top:48px;font-size:88px">낼 것부터 정하고<br>네 단계로 가요.</h1>
{step(1, "작은 게임 하나 완성", "범위를 줄여서 끝까지 만들고 영상을 남겨요")}
{step(2, "내가 쓴 코드 가려내기", "가져온 코드는 폴더를 나누고 출처를 적어요")}
{step(3, "핵심 기능 하나 설명", "문제, 고른 방법, 결과를 한 쪽에 적어요")}
{step(4, "한곳에 묶기", "pdf 한 부에 저장소와 영상 주소를 넣어요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 공고엔 없어요.</p>
"""

# 6 상담
I6 = f"""
<h1 style="margin-top:60px;font-size:92px">만들던 프로젝트,<br>그대로 가져오세요.</h1>
<p class="lead" style="margin-top:44px">정리하지 않아도 돼요.<br>없는 게 있으면 거기가 시작점이에요.</p>
<p class="body" style="margin-top:40px">실행되는 게임, 직접 쓴 코드, 따라 만든 강의 목록,<br>막힌 곳을 적은 메모가 있으면 빨리 정해져요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 27 미술학원, 전형부터 정해요 (2026-11-25, posts/2026-10-29_대전-미술학원) ----------
# 근거: 위 글(ZDNet Korea 2026.09.09 청강대 게임콘텐츠스쿨 2027학년도 모집 보도 — 입학정원 238명, 면접전형 수시 1차 88명·2차 50명,
# 실기전형 수시 1차 60명·4절지 4시간·주제 당일 공개, 면접전형 서류 2배수 → 1인당 15분 이내 심층 면접).
# 학원 구분·상담 질문은 작성자 의견이라 장마다 밝힌다. 손그림 실기 대비반 없음은 2026-10-29 사용자 확인. 기억 요소 = 거대한 글자 '실기 없이'.
# 경쟁률·학원비·과정 상세 없음.
O_CHIP, O_SERIES = "입시", "미술학원, 전형부터 정해요"

# 1 표지 — 거대한 '실기 없이'
O1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">대전에서 미술학원을 알아보는 중이라면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:200px;line-height:1;font-weight:800;letter-spacing:-6px;margin-left:-6px">실기 없이</span>
</div>
<h1 style="margin-top:90px;font-size:84px">손그림 시험 없이<br><span class="mark">뽑는 전형</span>이 있어요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">학원을 고르기 전에<br>전형부터 정해요.</p>
"""

# 2 두 전형 — 순서 아님
O2 = f"""
<h1 style="margin-top:48px;font-size:88px">전형이 다르면<br>시험도 달라요.</h1>
{submit("실기", "시험장에서 정해진 시간 안에 그려요<br>4절지 한 장, 4시간, 주제는 당일 공개")}
{submit("면접", "미리 만든 작품을 내고 면접을 봐요<br>서류로 두 배수, 한 명씩 15분 안쪽", True)}
<p class="body" style="margin-top:48px">둘 다 청강대 게임콘텐츠스쿨 전형이에요.<br>같은 학교 안에서도 이렇게 갈려요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">2027학년도 기준(ZDNet Korea 2026.09.09).<br>2028학년도는 요강이 나오면 다시 확인하세요.</p>
"""

# 3 모집 인원 — 큰 숫자 둘
O3 = f"""
<h1 style="margin-top:48px;font-size:88px">뽑는 인원은<br>면접전형이 더 많아요.</h1>
{adm("138", "명", "면접전형", "수시 1차 88명, 수시 2차 50명", True)}
{adm("60", "명", "실기전형", "수시 1차")}
<p class="body" style="margin-top:56px">면접전형은 포트폴리오가 필수예요.<br>낼 작품이 먼저 있어야 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">청강대 게임콘텐츠스쿨 2027학년도 입학정원 238명 기준<br>(ZDNet Korea 2026.09.09)</p>
"""

# 4 학원 구분 — 순서 아님, 작성자 의견
O4 = f"""
<h1 style="margin-top:48px;font-size:88px">그래서 다닐<br>학원도 갈려요.</h1>
{submit("실기", "소묘와 기초디자인<br>시간 안에 완성하는 연습<br>입시미술학원이 맞아요")}
{submit("포트폴리오", "디지털 완성작 여러 점, 제작 과정<br>말로 설명하기<br>게임·웹툰·일러스트 학원 쪽이에요", True)}
<p class="body" style="margin-top:48px">저희는 포트폴리오·면접 전형을 준비해요.<br>손그림 실기 대비반은 없어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">학원 구분은 저희 의견이에요.</p>
"""

# 5 상담 질문 — 순서 아님, 작성자 조언
O5 = f"""
<h1 style="margin-top:48px;font-size:88px">상담에 가면<br>이렇게 물어보세요.</h1>
{nq("포트폴리오 전형에 맞춰 봐 주시나요?", True)}
{nq("수업은 태블릿으로 하나요,<br>손그림으로 하나요?")}
{nq("끝나면 작품이 몇 점,<br>어떤 묶음으로 남나요?")}
{nq("면접 연습도 같이 하나요?")}
<p class="body" style="margin-top:48px">여러 학원에 똑같이 묻고<br>답을 나란히 놓아 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">질문은 저희가 권하는 거예요.</p>
"""

# 6 상담
O6 = f"""
<h1 style="margin-top:60px;font-size:92px">성적표와 그려 둔<br>그림을 가져오세요.</h1>
<p class="lead" style="margin-top:44px">어느 전형이 맞는지부터 같이 봐요.</p>
<p class="body" style="margin-top:40px">고1·고2는 겨울방학 전에 방향을 정해 두면<br>방학에 완성작을 만들 수 있어요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 28 게임 기획 포폴, 문서와 숫자 (2026-11-26, posts/2026-11-25_게임-기획자-포트폴리오) ----------
# 근거: 위 글(게임잡 게임 기획 공고 3건, 2026년 9~11월 등록, 2026-11-25 원문 대조 — 따옴표 안은 공고 문장의 일부를 그대로 옮김).
# 노트/포트폴리오 구분·혼자 쓸 때 빠지는 세 가지·준비 네 단계는 작성자 조언이라 장마다 밝힌다. 기억 요소 = 거대한 글자 '설정만?'.
# 회사명·학원비·과정 상세 없음. 한 글자 접두는 다 써서 28번부터 두 글자 접두(PL)를 쓴다.
PL_CHIP, PL_SERIES = "취업", "게임 기획 포폴, 문서와 숫자"

# 1 표지 — 거대한 '설정만?'
PL1 = f"""
<div style="margin-top:40px;font-size:40px;font-weight:600;color:{MIST};letter-spacing:-.5px">게임 기획 포트폴리오를 준비하고 있다면</div>
<div style="margin-top:8px;color:{NAVY};white-space:nowrap">
  <span style="display:block;font-size:240px;line-height:1;font-weight:800;letter-spacing:-8px;margin-left:-8px">설정만?</span>
</div>
<h1 style="margin-top:80px;font-size:84px">공고는 <span class="mark">문서와</span><br><span class="mark">숫자</span>를 봐요.</h1>
<p class="lead" style="margin-top:34px;color:{MIST}">게임 기획 공고 세 건에 적힌<br>요건을 옮겨 왔어요.</p>
"""

# 2 공고 문장 — 순서 아님
PL2 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에는 이렇게<br>적혀 있어요.</h1>
{submit("문서", "&quot;기획 의도를 명확하게 문서화&quot;<br>왜 넣는지부터 글로 써요", True)}
{submit("숫자", "&quot;스프레드시트 기반의 수치 모델&quot;<br>값과 계산식을 시트로 내요")}
{submit("엔진", "&quot;Unity 에디터를 활용한 콘텐츠 제작&quot;<br>에디터에서 직접 넣어 봐요")}
<p class="body" style="margin-top:48px">학력 칸은 세 건 다 '학력무관'이었어요.<br>경력 '무관'이어도 설계 경험을 적은 곳이 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">게임잡 게임 기획 공고 3건(2026년 9~11월 등록).<br>낼 것은 저희 해석이에요.</p>
"""

# 3 아이디어 노트와 다른 점 — 핵심 한 줄 오렌지 선
PL3 = f"""
<h1 style="margin-top:48px;font-size:88px">아이디어 노트와<br>뭐가 달라요?</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">읽는 사람이<br>달라요.</div>
</div>
<p class="body" style="margin-top:48px">아이디어 노트는 내가 읽어요.<br>포트폴리오는 그걸 보고 게임을 만들 사람이 읽어요.</p>
<p class="body" style="margin-top:36px">그래서 세계관과 캐릭터에 더해<br>규칙, 숫자, 계산한 과정까지 내요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 적힌 구분은 아니에요. 공고 문장을 읽고 저희가 나눠 봤어요.</p>
"""

# 4 혼자 쓸 때 빠지는 것 — 순서 아님
PL4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 쓰면<br>이게 빠져요.</h1>
{submit("이유", "기능 목록은 긴데<br>왜 있어야 하는지가 안 보여요", True)}
{submit("예외", "잘될 때 얘기만 있고<br>실패하거나 꺼질 때가 비어 있어요")}
{submit("근거", "숫자는 써 놨는데<br>계산한 식을 지워 버렸어요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 쪽수를 늘리기 전에<br>문서 하나를 끝까지 채워 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
PL5 = f"""
<h1 style="margin-top:48px;font-size:88px">시스템 하나로<br>네 단계를 가요.</h1>
{step(1, "시스템 하나 고르기", "게임 전체 말고 강화나 상점처럼 좁게 잡아요")}
{step(2, "문서로 쓰기", "왜 필요한지, 규칙, 예외, 화면 흐름 순으로 적어요")}
{step(3, "시트로 옮기기", "숫자를 스프레드시트에 넣고 계산식은 그대로 둬요")}
{step(4, "확인하고 묶기", "돌려 보고 고친 데를 적어 pdf 한 부로 묶어요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 공고엔 없어요.</p>
"""

# 6 상담
PL6 = f"""
<h1 style="margin-top:60px;font-size:92px">쓰던 기획서,<br>그대로 가져오세요.</h1>
<p class="lead" style="margin-top:44px">다듬지 않아도 돼요.<br>없는 게 있으면 거기가 시작점이에요.</p>
<p class="body" style="margin-top:40px">쓰다 만 기획서, 숫자를 넣어 본 시트,<br>오래 한 게임 메모가 있으면 빨리 정해져요.</p>
<div class="body" style="margin-top:56px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 29 인체 드로잉, 서 있는 그림만? (2026-11-27, posts/2026-10-23_인체-드로잉-기초) ----------
# 근거: 위 글(움직임 → 구조 → 비율 순서, 등신 기준, 하루 30분 루틴 — 일반적인 드로잉 학습 기준을 정리한 것으로 공식 기준이 아님을 장마다 밝힌다).
# 2026-11-27 후킹 규칙 첫 적용: 표지는 네이비 바탕 + 독자 상황을 묻는 큰 글자 + 한 장면 그림(같은 자세 넷, 다른 자세 하나),
# 답(연습 순서)은 2번 장부터. 마지막 장은 '저장' 유도 + 상담. 본사 계정(@sbsgame_academy) 2026-11 게시물 벤치마킹
# (합격작 분석 글의 '저장해 두고 꺼내 보세요' 마무리, 캡션의 번호 요약). 학원비·과정 상세·합격 보장 없음.
HB_CHIP, HB_SERIES = "입시", "인체 드로잉, 서 있는 그림만?"


def fig(pose, col, w=150, op=1.0):
    """단순 도형 인체(마네킹). pose: stand | sit | run"""
    limb = f'fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"'
    if pose == "stand":
        g = f"""<circle cx="60" cy="24" r="18" fill="{col}"/>
<rect x="41" y="50" width="38" height="66" rx="12" fill="{col}"/>
<polyline points="41,60 30,92 30,124" {limb}/><polyline points="79,60 90,92 90,124" {limb}/>
<polyline points="51,112 49,162 49,210" {limb}/><polyline points="69,112 71,162 71,210" {limb}/>"""
    elif pose == "sit":
        g = f"""<circle cx="52" cy="46" r="18" fill="{col}"/>
<rect x="33" y="72" width="38" height="64" rx="12" fill="{col}"/>
<polyline points="52,84 66,112 92,118" {limb}/>
<polyline points="52,132 98,134 100,208" {limb}/>
<line x1="22" y1="154" x2="76" y2="154" stroke="{col}" stroke-width="9" stroke-linecap="round" opacity=".45"/>
<line x1="30" y1="156" x2="30" y2="210" stroke="{col}" stroke-width="9" stroke-linecap="round" opacity=".45"/>
<line x1="68" y1="156" x2="68" y2="210" stroke="{col}" stroke-width="9" stroke-linecap="round" opacity=".45"/>"""
    else:
        g = f"""<g transform="rotate(16 60 86)"><circle cx="60" cy="26" r="18" fill="{col}"/>
<rect x="41" y="52" width="38" height="64" rx="12" fill="{col}"/></g>
<polyline points="70,62 96,80 108,56" {limb}/><polyline points="52,66 30,84 14,74" {limb}/>
<polyline points="54,116 86,140 76,190" {limb}/><polyline points="46,116 28,160 2,176" {limb}/>"""
    return f'<svg viewBox="-6 0 132 220" width="{w}" style="display:block;opacity:{op}" xmlns="http://www.w3.org/2000/svg">{g}</svg>'


def heads(n, big, label, note, hot=False, unit="등신"):
    """머리 n개 높이의 자. 비율(등신) 비교용."""
    col = ORANGE if hot else NAVY
    u, w = 46, 76
    h = n * u
    ticks = "".join(f'<line x1="4" y1="{4 + k * u}" x2="{w - 4}" y2="{4 + k * u}" stroke="{col}" stroke-width="4"/>' for k in range(1, int(n + 0.999)))
    svg = (f'<svg viewBox="0 0 {w} {h + 8}" width="{w}" style="display:block" xmlns="http://www.w3.org/2000/svg">'
           f'<rect x="4" y="4" width="{w - 8}" height="{h}" rx="14" fill="none" stroke="{col}" stroke-width="6"/>{ticks}'
           f'<circle cx="{w / 2}" cy="{4 + u / 2}" r="{u / 2 - 7}" fill="{col}"/></svg>')
    return f"""<div style="flex:1;display:flex;flex-direction:column;align-items:flex-start">
<div style="height:{8 * u + 8}px;display:flex;align-items:flex-end">{svg}</div>
<div style="margin-top:22px;font-size:62px;font-weight:800;letter-spacing:-2px;line-height:1;color:{col}">{big}<span style="font-size:30px;font-weight:700;letter-spacing:-.5px;margin-left:4px">{unit}</span></div>
<p class="body" style="margin-top:12px;font-size:32px;font-weight:700">{label}</p>
<p class="small" style="margin-top:2px">{note}</p></div>"""


def seg(flex, text, col):
    return f'<div style="flex:{flex};height:76px;background:{col};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:700;letter-spacing:-.5px">{text}</div>'


# 1 표지 — 네이비 바탕, 같은 자세 넷과 다른 자세 하나
HB1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">캐릭터는 매일 그리는데</div>
<div style="margin-top:14px;font-size:206px;line-height:1.02;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">서 있는<br>그림만?</div>
<div style="margin-top:40px;display:flex;align-items:flex-end;gap:28px">
{fig("stand", "#fff", 150, .5)}{fig("stand", "#fff", 150, .5)}{fig("stand", "#fff", 150, .5)}{fig("stand", "#fff", 150, .5)}{fig("run", ORANGE, 150)}
</div>
<h1 style="margin-top:44px;font-size:68px;letter-spacing:-2.5px">앉히면 몸이 꺾여 보이는<br>이유가 있어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">하루 30분 연습 순서를 담았어요.</p>
"""

# 2 순서 — 실제 순서이므로 번호
HB2 = f"""
<h1 style="margin-top:48px;font-size:88px">근육 이름부터<br>외우지 않아요.</h1>
{step(1, "움직임", "30초~2분 크로키로 몸의 기울기와 흐름을 잡아요", True)}
{step(2, "구조", "머리, 몸통, 골반을 상자와 원통으로 바꿔 그려요")}
{step(3, "비율", "머리 크기를 자로 삼아 길이를 재요")}
<p class="body" style="margin-top:52px">해부학은 그다음이에요.<br>자주 막히는 어깨, 손, 무릎부터 찾아봐요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">일반적인 연습 순서를 저희가 정리했어요. 공식 기준은 아니에요.</p>
"""

# 3 비율 — 머리 높이 자 세 개
HB3 = f"""
<h1 style="margin-top:48px;font-size:88px">비율은<br>머리로 재요.</h1>
<div style="margin-top:44px;display:flex;gap:26px;align-items:flex-end">
{heads(3, "2~3", "귀엽고 단순해요", "SD 캐릭터, 이모티콘")}
{heads(7.5, "7~7.5", "실제 사람에 가까워요", "기초 연습은 여기서", True)}
{heads(8, "8", "길고 늘씬해요", "게임, 웹툰 캐릭터", unit="등신 전후")}
</div>
<p class="body" style="margin-top:44px">7~7.5등신으로 기본을 익히고<br>그리고 싶은 화풍에 맞춰 늘리거나 줄여요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">대략의 기준이에요. 사람과 화풍에 따라 달라요.</p>
"""

# 4 하루 30분 — 실제 순서이므로 번호
HB4 = f"""
<h1 style="margin-top:48px;font-size:80px">하루 30분,<br>이렇게 나눠요.</h1>
<div style="margin-top:44px;display:flex;gap:6px">{seg(2, "10분", NAVY)}{seg(2, "10분", NAVY)}{seg(1, "5분", NAVY)}{seg(1, "5분", ORANGE)}</div>
{step(1, "크로키 10분", "1~2분짜리 포즈를 5~10장 빠르게 그려요")}
{step(2, "마네킹 10분", "그중 한 장을 도형으로 다시 세워요")}
{step(3, "부분 5분", "손, 발, 어깨 중 막히는 곳 하나만 봐요")}
{step(4, "내 캐릭터 5분", "오늘 익힌 포즈를 내 캐릭터에 옮겨요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">30분 기준 예시예요. 시간이 더 있으면 같은 비율로 늘려요.</p>
"""

# 5 작품으로 옮기기 — 세 자세
HB5 = f"""
<h1 style="margin-top:48px;font-size:84px">연습 그림과 작품이<br>따로 놀면 안 돼요.</h1>
<div style="margin-top:50px;display:flex;align-items:flex-end;gap:54px">
{fig("stand", NAVY, 150)}{fig("sit", NAVY, 150)}{fig("run", ORANGE, 150)}
</div>
<p class="body" style="margin-top:44px;font-weight:700">한 달 뒤, 같은 캐릭터를<br>서기, 앉기, 달리기 세 자세로 그려 보세요.</p>
<p class="body" style="margin-top:30px">포트폴리오·면접 전형은 완성작이 중심이에요.<br>자세가 다양한 작품은 기초를 같이 보여 줘요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">제출 형식과 분량은 학교마다 달라요. 모집요강에서 확인하세요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
HB6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>연습할 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">혼자 그리다 막히면<br>그린 그림을 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">크로키, 구조, 비율 중 뭐부터 할지 같이 봐요.</p>
<div class="body" style="margin-top:40px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 30 3D 포트폴리오, 렌더 한 장만? (2026-12-01, posts/2026-12-01_게임-3D-모델러-포트폴리오) ----------
# 근거: 위 글(게임잡 3D 모델러 공고 3건, 2026년 10~11월 등록, 2026-12-01 원문 열람 — 따옴표 안은 공고 문장의 일부를 그대로 옮김).
# 렌더/포트폴리오 구분·혼자 만들 때 빠지는 세 가지·준비 네 단계는 작성자 조언이라 장마다 밝힌다.
# 후킹 규칙(적용규칙.md '멈추게 하는 표지'): 표지는 답 대신 상황을 묻고(렌더 한 장만?), 장면 = 채워진 칸 하나와 빈 칸 셋. 마지막 장은 저장 → 상담.
# 회사명·학원비·과정 상세 없음. 같은 날 릴스 r29의 정보 판과 같은 내용.
MD_CHIP, MD_SERIES = "취업", "3D 포트폴리오, 렌더 한 장만?"


def md_box(filled):
    if filled:
        return (f'<div style="width:176px;height:176px;background:#fff;display:flex;align-items:center;justify-content:center">'
                f'<div style="width:104px;height:104px;border-radius:50%;background:{ORANGE}"></div></div>')
    return (f'<div style="width:176px;height:176px;border:5px dashed {W70};display:flex;align-items:center;justify-content:center;'
            f'font-size:84px;font-weight:800;color:{W70}">?</div>')


# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(채워진 칸 하나, 빈 칸 셋)
MD1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">3D 모델링을 혼자 익히고 있다면</div>
<div style="margin-top:14px;font-size:206px;line-height:1.02;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">렌더<br>한 장만?</div>
<div style="margin-top:44px;display:flex;align-items:center;gap:28px">
{md_box(True)}{md_box(False)}{md_box(False)}{md_box(False)}
</div>
<h1 style="margin-top:48px;font-size:68px;letter-spacing:-2.5px">공고가 적어 둔 화면은<br>따로 있어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">빠뜨리기 쉬운 세 가지를 담았어요.</p>
"""

# 2 렌더 한 장과 포트폴리오 — 핵심 한 줄 오렌지 선
MD2 = f"""
<h1 style="margin-top:48px;font-size:88px">렌더 한 장과<br>포트폴리오는 달라요.</h1>
<div style="margin-top:52px;padding-left:28px;border-left:14px solid {ORANGE}">
<div style="font-size:60px;font-weight:800;letter-spacing:-2px;line-height:1.15">게임에 넣을 수 있는지<br>까지 보여 줘요.</div>
</div>
<p class="body" style="margin-top:48px">렌더 한 장은 조명과 각도를 골라 찍은<br>완성 화면이에요.</p>
<p class="body" style="margin-top:36px">포트폴리오에는 격자선, 텍스처 맵,<br>엔진에 넣은 화면이 같이 들어가요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 적힌 구분은 아니에요. 공고 문장을 읽고 저희가 나눠 봤어요.</p>
"""

# 3 공고 문장 — 순서 아님
MD3 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에는 이렇게<br>적혀 있어요.</h1>
{submit("툴", "&quot;모델링 작업에 능숙하신 분 (MAX)&quot;<br>격자선이 보이는 화면으로 내요", True)}
{submit("질감", "&quot;텍스쳐 작업에 능숙하신 분&quot;<br>펼친 UV와 텍스처 맵으로 내요")}
{submit("엔진", "&quot;Unreal Engine 활용 능력&quot;<br>엔진에 넣어 찍은 화면으로 내요")}
<p class="body" style="margin-top:48px">포트폴리오는 두 건이 필수라고 적었어요.<br>서류 뒤에 과제가 붙는 곳도 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">게임잡 3D 모델러 공고 3건(2026년 10~11월 등록). 낼 것은 저희 해석이에요.</p>
"""

# 4 혼자 만들 때 빠지는 것 — 순서 아님
MD4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 만들면<br>이게 빠져요.</h1>
{submit("격자선", "렌더 이미지만 있어서<br>면을 어떻게 나눴는지 안 보여요", True)}
{submit("게임용", "조각한 원본만 있고<br>면을 줄인 모델이 없어요")}
{submit("엔진", "툴 안에서 찍은 화면뿐이라<br>게임 조명 아래 모습을 몰라요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 작품 수를 늘리기 전에<br>하나를 엔진까지 넣어 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
MD5 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "작품 하나 정하기", "캐릭터와 배경 중 한쪽, 원화 한 장을 정해요")}
{step(2, "조각하고 면 줄이기", "지브러쉬로 조각하고 3ds Max에서 줄여요")}
{step(3, "질감 입히기", "서브스턴스 페인터로 입히고 맵을 남겨요")}
{step(4, "엔진에 넣고 묶기", "엔진에서 찍고 면 수를 적어요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 공고엔 없어요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
MD6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>묶을 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">만들던 모델을<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">격자선, 텍스처 맵, 엔진 화면 중<br>뭐가 비었는지 같이 봐요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 31 웹툰 작가, 1화는 끝냈나요? (2026-12-02, posts/2026-12-02_웹툰-작가-되는-법) ----------
# 근거: 위 글(2026 고등학생 웹툰 공모전 요강의 접수서류 "최소 20컷"·2화 스토리라인, 2026년 5월 플랫폼 웹툰 모집 기사의 제출물,
# 사람인 웹툰 제작사 공고 4건 2026년 11~12월 — 따옴표 안은 요강·공고 문장의 일부를 그대로 옮김. 2026-12-02 원문 열람).
# 세 갈래 구분·혼자 할 때 막히는 세 군데·준비 네 단계는 작성자 정리·조언이라 장마다 밝힌다.
# 후킹 규칙(적용규칙.md '멈추게 하는 표지'): 표지는 답 대신 상황을 묻고(1화는 끝냈나요?), 장면 = 스무 칸 중 세 칸만 채워진 원고. 마지막 장은 저장 → 상담.
# 플랫폼·회사명·학원비·과정 상세 없음. 같은 날 릴스 r30의 정보 판과 같은 내용.
WT_CHIP, WT_SERIES = "웹툰", "웹툰 작가, 1화는 끝냈나요?"


def wt_cuts(done, total=20, per=10):
    cells = []
    for i in range(total):
        if i < done:
            cells.append('<div style="width:72px;height:72px;background:#fff"></div>')
        else:
            cells.append(f'<div style="width:72px;height:72px;border:4px dashed {W70}"></div>')
    rows = "".join(f'<div style="display:flex;gap:14px">{"".join(cells[r:r + per])}</div>' for r in range(0, total, per))
    return f'<div style="display:flex;flex-direction:column;gap:14px">{rows}</div>'


# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(스무 칸 중 세 칸)
WT1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">웹툰 작가가 되고 싶다면</div>
<div style="margin-top:14px;font-size:206px;line-height:1.02;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">1화는<br>끝냈나요?</div>
<div style="margin-top:44px">{wt_cuts(3)}</div>
<p class="small" style="margin-top:14px">스무 칸 중 세 칸</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">공모전은 완성한<br>1화부터 받아요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">세 갈래 길과 길마다 내는 것을 담았어요.</p>
"""

# 2 세 갈래 — 순서 아님
WT2 = f"""
<h1 style="margin-top:48px;font-size:88px">웹툰 작가가 되는<br>길은 세 갈래예요.</h1>
{submit("올리기", "플랫폼 도전 코너에 연재하면서<br>독자 반응을 쌓아요", True)}
{submit("공모·투고", "정해진 기간에<br>원고와 기획안을 내요")}
{submit("제작사", "펜터치, 채색, 콘티 가운데<br>한 파트로 취업해요")}
<p class="body" style="margin-top:48px">어느 길로 가도 그림 실력만 보지는 않아요.<br>끝낸 원고를 같이 내라고 해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">세 갈래로 나눈 건 저희 정리예요. 한 길만 골라야 하는 것도 아니에요.</p>
"""

# 3 요강과 공고 문장 — 순서 아님
WT3 = f"""
<h1 style="margin-top:48px;font-size:88px">요강과 공고에는<br>이렇게 적혀 있어요.</h1>
{submit("공모", "1화 완성 원고 &quot;최소 20컷&quot;<br>2화는 스토리라인으로 냈어요", True)}
{submit("투고", "전체 시놉시스, 1화 완성 원고<br>2~3화 분량 그림 콘티")}
{submit("제작사", "&quot;서류심사: 포트폴리오 100%&quot;<br>서류 뒤에 사전과제가 붙어요")}
<p class="body" style="margin-top:48px">제작사 공고 네 건 중 세 건은<br>신입도 지원할 수 있다고 적었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">2026년 고등학생 웹툰 공모전 요강, 5월 플랫폼 모집 기사, 사람인 공고 4건(11~12월).</p>
"""

# 4 혼자 할 때 막히는 곳 — 순서 아님
WT4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 하면<br>여기서 막혀요.</h1>
{submit("1화", "캐릭터 그림은 많은데<br>끝까지 그린 한 화가 없어요", True)}
{submit("콘티", "컷을 안 나누고 바로 그리다가<br>중간에 멈춰요")}
{submit("시간", "한 화에 며칠 걸리는지<br>재 본 적이 없어요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 새 캐릭터 말고<br>짧은 이야기 하나를 끝내 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">요강이나 공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
WT5 = f"""
<h1 style="margin-top:48px;font-size:88px">요강에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "길 정하기", "내 이야기를 연재할지 한 파트로 취업할지 골라요")}
{step(2, "콘티로 끝까지 가기", "짧은 이야기 하나를 컷으로 나눠요")}
{step(3, "1화 완성하기", "20컷부터 채색까지 끝내고 걸린 시간을 적어요")}
{step(4, "요강에 맞춰 묶기", "시놉시스와 다음 화 콘티를 붙여요", True)}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 요강엔 없어요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
WT6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>원고 시작할 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">그리던 원고를<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">1화, 콘티, 걸린 시간 중<br>어디가 비었는지 같이 봐요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ---------- 32 웹툰 PD, 그림 못 그려도 될까요? (2026-12-03, posts/2026-12-03_웹툰-PD-되는-법) ----------
# 근거: 위 글(사람인 웹툰 PD 채용 공고 4건 2026년 11월 접수 시작 — 따옴표 안은 공고 주요업무·필수사항 문장의 일부를 그대로 옮김,
# 한국고용정보원 직업사전 '웹툰PD' 항목. 2026-12-03 원문 열람).
# 혼자 할 때 막히는 세 군데·준비 네 단계는 작성자 의견·조언이라 장마다 밝힌다.
# 후킹 규칙(적용규칙.md '멈추게 하는 표지'): 표지는 답 대신 상황을 묻고(웹툰 PD는 될까요?), 장면 = 공고 네 장과 큰 숫자 0건. 마지막 장은 저장 → 상담.
# 회사명·학원비·과정 상세 없음. 같은 날 릴스 r31의 정보 판과 같은 내용.
PD_CHIP, PD_SERIES = "웹툰", "웹툰 PD, 그림 못 그려도 될까요?"


def pd_sheet():
    line = f'<div style="height:10px;background:{W70};margin-top:16px"></div>'
    return (f'<div style="width:128px;height:168px;border:4px solid #fff;padding:20px 18px 0">'
            f'<div style="height:14px;width:60%;background:#fff"></div>{line}{line}'
            f'<div style="height:10px;width:70%;background:{W70};margin-top:16px"></div></div>')


# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(공고 네 장, 0건)
PD1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">웹툰은 좋아하는데 그림은 자신 없다면</div>
<div style="margin-top:14px;font-size:196px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">웹툰 PD는<br>될까요?</div>
<div style="margin-top:44px;display:flex;align-items:flex-end;gap:20px">
{pd_sheet()}{pd_sheet()}{pd_sheet()}{pd_sheet()}
<div style="margin-left:26px;font-size:168px;line-height:.9;font-weight:800;letter-spacing:-6px;color:{ORANGE}">0건</div>
</div>
<p class="small" style="margin-top:14px">공고 네 건 중 작화 실력을 자격요건에 적은 곳</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">공고는 다른 걸<br>물었어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">PD가 하는 일과 공고가 찾는 사람을 담았어요.</p>
"""

# 2 하는 일 — 순서 아님
PD2 = f"""
<h1 style="margin-top:48px;font-size:88px">웹툰 PD는<br>이런 일을 해요.</h1>
{submit("기획", "&quot;웹툰 기획 및<br>제작 일정 관리&quot;", True)}
{submit("작가", "&quot;작가 서치, 테스트,<br>매칭 및 계약 업무&quot;")}
{submit("원고", "&quot;원고 검수 및<br>퀄리티 관리&quot;")}
<p class="body" style="margin-top:48px">네 건 모두 작가와 소통하거나 관리하는 일을<br>주요업무에 넣었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">따옴표 안은 공고 주요업무 칸의 문장 일부예요. 사람인 웹툰 PD 공고 4건(2026년 11월 접수 시작).</p>
"""

# 3 공고가 찾는 사람 — 순서 아님
PD3 = f"""
<h1 style="margin-top:48px;font-size:88px">공고는 이런<br>사람을 찾아요.</h1>
{submit("읽은 양", "&quot;장르 불문 웹소설,<br>웹툰 애독자&quot;", True)}
{submit("툴", "세 건이 포토샵이나<br>클립스튜디오를 적었어요")}
{submit("문서", "세 건이 문서 작성이나<br>사무 프로그램을 적었어요")}
<p class="body" style="margin-top:48px">네 건 중 두 건은 신입 지원을 받았어요.<br>작화 실력을 자격요건에 적은 곳은 없었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">사람인 웹툰 PD 공고 4건(2026년 11월 접수 시작, 12월 3일 열람). 공고는 달마다 바뀌어요.</p>
"""

# 4 혼자 할 때 막히는 곳 — 순서 아님
PD4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 하면<br>여기서 막혀요.</h1>
{submit("읽기", "많이 봤는데 왜 재미있는지<br>적어 본 적이 없어요", True)}
{submit("기획안", "아이디어는 있는데<br>끝까지 쓴 기획안이 없어요")}
{submit("원고 파일", "컷을 옮기거나 대사를<br>넣어 본 적이 없어요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 새 작품을 더 읽기 전에<br>읽은 작품 하나를 글로 정리해 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
PD5 = f"""
<h1 style="margin-top:48px;font-size:88px">공고에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "읽고 적기", "다섯 편을 골라 다음 화를 누르는 이유를 적어요")}
{step(2, "원고 파일 다뤄 보기", "포토샵, 클립스튜디오로 대사를 넣고 컷을 옮겨요")}
{step(3, "기획안 한 편 끝내기", "한 줄 소개부터 1~3화 글콘티까지 써요", True)}
{step(4, "공고에 맞춰 묶기", "기획안은 포트폴리오로, 읽은 기록은 자기소개서로")}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 공고엔 없어요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
PD6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>기획안 쓸 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">읽은 작품 목록을<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">읽은 기록, 기획안, 원고 파일 중<br>어디가 비었는지 같이 봐요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

WN_CHIP, WN_SERIES = "웹소설", "웹소설, 어디에 내야 작가가 될까요?"

# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(큰 숫자 54.9%)
WN1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">글은 쓰고 있는데 낼 곳을 모르겠다면</div>
<div style="margin-top:14px;font-size:196px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">웹소설,<br>어디에 내요?</div>
<div style="margin-top:40px;font-size:200px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE}">54.9%</div>
<p class="small" style="margin-top:16px">작가 800명 중 무료 연재로 데뷔했다고 답한 비율(2024년 실태조사)</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">가장 많은 길은<br>무료 연재였어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">데뷔 경로와 실제로 내는 분량을 담았어요.</p>
"""

# 2 데뷔 경로 — 조사 수치, 순서 아님
WN2 = f"""
<h1 style="margin-top:48px;font-size:88px">작가들은 이 길로<br>데뷔했어요.</h1>
{submit("54.9%", "무료 웹소설 플랫폼에<br>올린 뒤 데뷔", True)}
{submit("11.5%", "웹소설 공모전<br>이후 데뷔")}
{submit("10.0%", "회사나 플랫폼의<br>직접 섭외")}
<p class="body" style="margin-top:48px">연재 경험이 있는 창작자 800명에게<br>처음 데뷔한 경로를 물은 결과예요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">문화체육관광부·한국출판문화산업진흥원 2024년 웹소설 산업 현황 실태조사(조사 2024년 10~12월). 응답자 기준이에요.</p>
"""

# 3 실제로 내는 것 — 순서 아님
WN3 = f"""
<h1 style="margin-top:48px;font-size:88px">내려면 이만큼은<br>써야 해요.</h1>
{submit("투고", "&quot;3만자(6화)<br>이상의 원고&quot;", True)}
{submit("시놉시스", "&quot;작품 기승전결,<br>캐릭터 소개 포함&quot;")}
{submit("공모전", "&quot;최소 30화 이상 연재 또는<br>글자수 12만 자 이상&quot;")}
<p class="body" style="margin-top:48px">투고 양식 두 건과 2026년에 열린 공모전<br>한 건의 예시예요. 내는 곳마다 달라요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">따옴표 안은 투고 양식과 공모전 요강의 문장 일부예요(2026년 12월 4일 열람). 양식과 요강은 바뀌어요.</p>
"""

# 4 혼자 쓸 때 막히는 곳 — 순서 아님
WN4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 쓰면<br>여기서 막혀요.</h1>
{submit("1화", "첫 화만 고치느라<br>5화를 넘긴 적이 없어요", True)}
{submit("결말", "시놉시스의 기승전결에서<br>끝을 못 써요")}
{submit("독자", "어느 화에서 늘어지는지<br>혼자서는 안 보여요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 새 작품을 시작하기 전에<br>지금 원고의 끝부터 정해 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">조사나 요강에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
WN5 = f"""
<h1 style="margin-top:48px;font-size:88px">분량에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "장르와 올릴 곳 정하기", "그곳 연재작의 1~5화를 읽어요")}
{step(2, "시놉시스 한 장 쓰기", "한 줄 소개, 기승전결, 주요 인물을 적어요")}
{step(3, "3만 자까지 쓰기", "앞 화는 고치지 말고 끝까지 가요", True)}
{step(4, "30화까지 이어 쓰기", "무료 연재로 올리면서 독자 반응을 봐요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 양식이나 요강엔 없어요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
WN6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>글이 막힐 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">쓰던 원고를<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">어디까지 썼는지 보고<br>몇 번째 단계부터 할지 같이 정해요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

WA_CHIP, WA_SERIES = "웹툰", "웹툰 어시스턴트, 신입도 뽑을까요?"

# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(큰 숫자 5건 중 4건)
WA1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">그림이 아직 부족한 것 같아 망설인다면</div>
<div style="margin-top:14px;font-size:196px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">어시스턴트,<br>신입 뽑아요?</div>
<div style="margin-top:40px;font-size:176px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE};white-space:nowrap">5건 중 4건</div>
<p class="small" style="margin-top:16px">웹툰 제작사 어시스턴트 공고 다섯 건 중 신입 지원을 받은 수(2026년 12월 5일 열람)</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">뽑아요. 대신<br>그림 테스트를 봐요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">맡는 일과 준비 순서를 담았어요.</p>
"""

# 2 맡는 일 — 공정, 순서 아님
WA2 = f"""
<h1 style="margin-top:48px;font-size:88px">어시스턴트는<br>한 공정을 맡아요.</h1>
{submit("선화", "콘티를 바탕으로<br>스케치와 선을 그려요", True)}
{submit("채색", "끊어진 선을 잇고<br>면을 나눠 색을 칠해요")}
{submit("후보정", "채색이 끝난 원고에<br>이펙트와 집중선을 넣어요")}
<p class="body" style="margin-top:48px">배경만 맡을 사람을 따로 뽑는<br>공고도 있었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고의 주요업무 칸과 한국고용정보원 직업사전 '만화컬러작가' 항목(2023년 조사)에서 옮겼어요.</p>
"""

# 3 공고가 본 것 — 센 결과, 순서 아님
WA3 = f"""
<h1 style="margin-top:48px;font-size:88px">공고 다섯 건은<br>이렇게 뽑았어요.</h1>
{submit("4건", "신입도 지원할 수 있다고<br>적었어요", True)}
{submit("4건", "서류 다음에 그림 테스트나<br>과제를 봤어요")}
{submit("2건", "제출서류에 포트폴리오를<br>적었어요")}
<p class="body" style="margin-top:48px">다섯 건을 읽고 센 결과예요. 예시일 뿐이니<br>지원할 공고는 직접 열어 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">채용 사이트에 올라온 웹툰 제작사 공고 다섯 건(2026년 12월 5일 열람). 공고는 수시로 바뀌어요.</p>
"""

# 4 혼자 준비할 때 막히는 곳 — 순서 아님
WA4 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 준비하면<br>여기서 막혀요.</h1>
{submit("그림체", "남이 그린 선 위에<br>작업해 본 적이 없어요", True)}
{submit("분량", "한 장은 잘 그리는데<br>20컷을 고르게 못 맞춰요")}
{submit("기록", "작업 전 파일이 없어서<br>내가 맡은 몫이 안 보여요")}
<p class="body" style="margin-top:48px">하나라도 내 얘기라면 새 그림을 늘리기보다<br>한 공정을 연속된 컷으로 연습해 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공고에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
WA5 = f"""
<h1 style="margin-top:48px;font-size:88px">테스트에서 거꾸로<br>잡은 네 단계.</h1>
{step(1, "공정 하나 고르기", "선화, 채색, 배경, 후보정 중에서 정해요")}
{step(2, "남의 선 위에서 연습하기", "친구와 원고를 바꿔 내 공정만 맡아요")}
{step(3, "연속된 컷으로 늘리기", "20컷 넘게 같은 품질로 끝내요", True)}
{step(4, "전후를 나란히 묶기", "받은 상태와 끝낸 상태를 같이 보여 줘요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">이 순서는 저희가 권하는 거예요. 공고엔 없어요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
WA6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>지원 준비할 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">그려 둔 그림을<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">선화든 채색이든 보고<br>어느 공정부터 할지 같이 정해요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

UB_CHIP, UB_SERIES = "개발", "유니티 강의, 다 따라 했는데 멈췄나요?"

# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(큰 글자 C# 5가지)
UB1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">유니티 강의는 끝까지 따라 했는데</div>
<div style="margin-top:14px;font-size:182px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">빈 프로젝트,<br>첫 줄 써져요?</div>
<div style="margin-top:40px;font-size:176px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE};white-space:nowrap">C# 5가지</div>
<p class="small" style="margin-top:16px">첫 게임에 쓰는 기초 문법 수예요. 입문 예제를 보고 저희가 묶은 기준이에요.</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">문법이 모자라서<br>멈춘 게 아닐 수 있어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">막히는 곳과 푸는 방법을 담았어요.</p>
"""

# 2 혼자 할 때 막히는 곳 — 순서 아님
UB2 = f"""
<h1 style="margin-top:48px;font-size:88px">혼자 하면<br>여기서 막혀요.</h1>
{submit("버전", "강의마다 버전이 달라<br>메뉴를 찾다 시간이 가요", True)}
{submit("첫 줄", "따라 할 땐 되는데<br>빈 프로젝트에선 못 써요")}
{submit("오류", "빨간 메시지를 안 읽고<br>강의부터 다시 틀어요")}
<p class="body" style="margin-top:48px">기능은 여러 개 만들었는데 끝까지 완성한<br>게임이 없다면 그것도 같은 신호예요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">공식 자료에 있는 말이 아니라 저희 의견이에요.</p>
"""

# 3 첫 게임에 쓰는 C# — 순서 아님
UB3 = f"""
<h1 style="margin-top:48px;font-size:88px">첫 게임에 쓰는<br>C#은 다섯 가지.</h1>
{submit("변수·조건문", "값을 담고<br>맞는지 판정해요", True)}
{submit("반복문", "여러 개를<br>한 번에 다뤄요")}
{submit("함수·클래스", "기능을 묶고<br>스크립트의 틀을 잡아요")}
<p class="body" style="margin-top:48px">나머지 문법은 게임을 만들다<br>필요해질 때 찾아봐도 늦지 않아요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">입문 예제에 쓰이는 문법을 저희가 묶은 기준이에요. 취업까지 보면 더 필요해요.</p>
"""

# 4 푸는 방법 — 순서 아님
UB4 = f"""
<h1 style="margin-top:48px;font-size:88px">막혔을 땐<br>이렇게 풀어요.</h1>
{submit("버전", "강의 하나를 정하고<br>그 버전으로 맞춰요", True)}
{submit("첫 줄", "따라 만든 게임의<br>규칙 하나만 바꿔 봐요")}
{submit("오류", "Console 창에서 파일 이름과<br>줄 번호부터 봐요")}
<p class="body" style="margin-top:48px">피하는 게임을 모으는 게임으로<br>바꾸는 정도면 충분해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">저희가 권하는 방법이에요.</p>
"""

# 5 순서 — 실제 순서이므로 번호
UB5 = f"""
<h1 style="margin-top:48px;font-size:88px">설치부터 완성까지<br>이 순서로 가요.</h1>
{step(1, "강의와 같은 버전 설치하기", "강의를 아직 안 골랐다면 Unity 6.3 LTS")}
{step(2, "에디터와 오브젝트 익히기", "컴포넌트를 붙였다 떼 봐요")}
{step(3, "C# 스크립트 붙이기", "키를 누르면 움직이게 해요", True)}
{step(4, "작은 게임 하나 끝내기", "시작 화면과 게임 오버까지 만들어요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">Unity 매뉴얼의 시작 안내를 바탕으로 저희가 묶은 순서예요. 버전은 2026년 12월 7일 기준이에요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
UB6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>유니티 막힐 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">만들다 멈춘 프로젝트를<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">어디서 멈췄는지 보고<br>다음 한 달에 할 일을 같이 정해요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ── 36 「웹툰 학원, 뭘 보고 골라요?」 (2026-12-08) — posts/2026-12-08_웹툰-학원-고르는-법
WS_CHIP, WS_SERIES = "웹툰", "웹툰 학원, 뭘 보고 골라요?"

# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(큰 글자 네 종류)
WS1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">웹툰 학원을 검색했는데</div>
<div style="margin-top:14px;font-size:182px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">웹툰 학원,<br>다 같을까요?</div>
<div style="margin-top:40px;font-size:176px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE};white-space:nowrap">네 종류</div>
<p class="small" style="margin-top:16px">목적에 따라 저희가 나눈 구분이에요.</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">목적을 먼저 정해야<br>학원을 고를 수 있어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">종류와 상담 질문을 담았어요.</p>
"""

# 2 네 종류 — 순서 아님
WS2 = f"""
<h1 style="margin-top:48px;font-size:88px">‘웹툰 학원’은<br>네 종류예요.</h1>
{submit("취미 화실", "디지털 드로잉과<br>짧은 만화를 그려요", True)}
{submit("입시 미술", "고사장에서 보는<br>실기를 연습해요")}
{submit("데뷔·취업", "작화에 콘티와<br>연출까지 배워요")}
{submit("국비 과정", "고용24에 등록된<br>훈련과정이에요")}
<p class="small" style="margin-top:auto;padding-bottom:40px">법으로 정한 구분이 아니라 저희가 나눈 거예요.</p>
"""

# 3 목적별로 먼저 볼 것 — 순서 아님
WS3 = f"""
<h1 style="margin-top:48px;font-size:88px">목적마다<br>먼저 볼 게 달라요.</h1>
{submit("취미", "오가기 편한지<br>시간이 맞는지 봐요", True)}
{submit("입시", "낼 전형이 실기인지<br>면접인지부터 정해요")}
{submit("데뷔·취업", "끝났을 때 원고가<br>남는지 봐요")}
<p class="body" style="margin-top:48px">국비로 배우려면 상담에서<br>과정부터 확인해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">저희가 권하는 기준이에요.</p>
"""

# 4 상담 질문 — 순서 아님
WS4 = f"""
<h1 style="margin-top:48px;font-size:88px">상담에서<br>이걸 물어보세요.</h1>
{submit("결과물", "끝나면 원고가<br>얼마나 남나요?", True)}
{submit("피드백", "누가 얼마나 자주<br>원고를 봐 주나요?")}
{submit("연출", "작화만인가요,<br>콘티까지 다루나요?")}
<p class="body" style="margin-top:48px">같은 질문을 두 곳에 하고<br>답을 나란히 적어 보세요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">저희가 권하는 질문이에요.</p>
"""

# 5 국비 순서 — 실제 순서이므로 번호
WS5 = f"""
<h1 style="margin-top:48px;font-size:88px">국비로 배운다면<br>이 순서로 가요.</h1>
{step(1, "학원 상담하기", "카드 대상 과정인지 물어봐요", True)}
{step(2, "과정 확인하기", "고용24에서 과정 이름으로 찾아요")}
{step(3, "카드 신청하기", "고용24나 고용센터에서 신청해요")}
<p class="body" style="margin-top:48px">카드부터 만들면 과정에 따라<br>입과가 안 될 수 있어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">신청하는 곳은 고용24 발급안내 기준이에요(2026년 12월 8일 확인). 순서는 저희가 권하는 거예요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
WS6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>상담 가기 전에<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">그려 둔 컷을<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">목적에 맞는 과정인지 보고<br>어디서 시작할지 같이 정해요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ── 37 「캐릭터 그림, 얼굴만 그렸나요?」 (2026-12-09) — posts/2026-10-08_게임-캐릭터-디자인
CD_CHIP, CD_SERIES = "게임원화", "캐릭터 그림, 얼굴만 그렸나요?"

# 1 표지 — 네이비 바탕, 상황을 묻는 큰 글자 + 한 장면(큰 글자 실루엣)
CD1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">캐릭터 그림은 많은데</div>
<div style="margin-top:14px;font-size:182px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">얼굴만<br>그렸나요?</div>
<div style="margin-top:40px;font-size:176px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE};white-space:nowrap">실루엣</div>
<p class="small" style="margin-top:16px">검게 칠해도 누군지 보이나요?</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">디자인은 다시 그릴 수<br>있게 설계하는 일이에요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">순서와 포폴 구성을 담았어요.</p>
"""

# 2 일러스트와 디자인 — 순서 아님
CD2 = f"""
<h1 style="margin-top:48px;font-size:88px">일러스트와 디자인은<br>보는 게 달라요.</h1>
{submit("일러스트", "한 장면의 분위기와<br>완성도를 봐요", True)}
{submit("디자인", "알아보기 쉬운지,<br>다시 그릴 수 있는지 봐요")}
<p class="body" style="margin-top:48px">원화를 보고 3D 모델러와<br>애니메이터가 작업해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">저희가 정리한 구분이에요.</p>
"""

# 3 형태가 주는 인상 — 순서 아님
CD3 = f"""
<h1 style="margin-top:48px;font-size:88px">형태가 성격을<br>먼저 말해요.</h1>
{submit("원·곡선", "친근하고 부드러운<br>인상을 줘요", True)}
{submit("사각형", "안정감과 힘이<br>느껴져요")}
{submit("삼각형", "속도와 위협이<br>느껴져요")}
<p class="body" style="margin-top:48px">큰 덩어리와 장식에<br>다른 도형을 섞어도 돼요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">형태별 인상은 캐릭터 디자인 실무 자료 기준이에요.</p>
"""

# 4 디자인 순서 — 실제 순서이므로 번호
CD4 = f"""
<h1 style="margin-top:48px;font-size:88px">큰 형태에서<br>디테일 순으로 가요.</h1>
{step(1, "키워드와 형태 정하기", "성격·직업·속성과 주 도형", True)}
{step(2, "실루엣 여러 안 그리기", "검은색으로 5~10개 그려요")}
{step(3, "흑백 확인 뒤 색 정하기", "주색·보조색·포인트색")}
{step(4, "설정 시트로 묶기", "앞·옆·뒤, 표정, 소품")}
<p class="small" style="margin-top:auto;padding-bottom:40px">순서는 저희가 권하는 거예요.</p>
"""

# 5 포트폴리오 구성 — 순서 아님
CD5 = f"""
<h1 style="margin-top:48px;font-size:88px">포폴에는<br>과정을 같이 넣어요.</h1>
{submit("실루엣 시안", "여러 안에서<br>하나를 고른 과정", True)}
{submit("설정 시트", "앞·옆·뒤 모습과<br>색상표")}
{submit("표정 시트", "표정 4~6개와<br>대표 포즈")}
{submit("완성 그림", "설정이 장면에서<br>어떻게 보이는지")}
<p class="small" style="margin-top:auto;padding-bottom:40px">입시는 지원 학교 모집요강의 제출 형식을 먼저 확인해요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
CD6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>캐릭터 그릴 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">그려 둔 캐릭터를<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">실루엣과 설정 시트까지<br>포폴 구성을 같이 정해요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

# ── 38 비전공자 게임회사 취업 (2026-12-10, 근거: posts/2026-12-09_비전공자-게임회사-취업) ──
NM_CHIP, NM_SERIES = "취업", "전공 아닌데, 게임회사 지원돼요?"

# 1 표지 — 네이비 바탕, 독자의 걱정을 묻는 큰 글자 + 한 장면(읽은 공고 수)
NM1 = f"""{DARK}
<div style="margin-top:26px;font-size:42px;font-weight:600;color:{W70};letter-spacing:-.5px">전공이 아닌데</div>
<div style="margin-top:14px;font-size:176px;line-height:1.04;font-weight:800;letter-spacing:-9px;margin-left:-8px;white-space:nowrap">지원해도<br>되나요?</div>
<div style="margin-top:40px;font-size:190px;line-height:.9;font-weight:800;letter-spacing:-8px;color:{ORANGE};white-space:nowrap">21건</div>
<p class="small" style="margin-top:16px">신입·경력 무관 공고를 읽어 봤어요.</p>
<h1 style="margin-top:36px;font-size:68px;letter-spacing:-2.5px">학력 칸은 모두<br>'학력무관'이었어요.</h1>
<p class="lead" style="margin-top:20px;color:{W70}">대신 뭘 보는지 담았어요.</p>
"""

# 2 전공 표기 — 순서 아님
NM2 = f"""
<h1 style="margin-top:48px;font-size:88px">전공을 적은 공고는<br>19건 중 4건.</h1>
{fact("21", "건", "학력 칸이 '학력무관'", "읽은 공고 21건 모두")}
{fact("4", "건", "전공을 적은 공고", "본문을 읽은 19건 가운데", True)}
<p class="body" style="margin-top:52px">4건 중 3건은 프로그래밍 공고였어요.<br>지원할 공고마다 자격요건을 확인해요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">채용 사이트의 신입·경력 무관 공고 21건, 2026.12.9에 읽었어요.<br>표본이 작아 채용 시장 전체를 대표하지는 않아요.</p>
"""

# 3 전공 대신 보는 것 — 순서 아님
NM3 = f"""
<h1 style="margin-top:48px;font-size:88px">전공 대신<br>작업물을 받았어요.</h1>
{fact("19", "건", "포트폴리오·작업 문서", "본문을 읽은 19건 모두", True)}
{fact("10", "건", "과제·테스트 전형", "19건 가운데 전형에 적은 공고")}
<p class="body" style="margin-top:52px">전공 칸은 비어 있어도<br>작업물 칸이 빈 공고는 없었어요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">같은 공고 21건 기준. 포트폴리오를 '필수'로 적은 공고는 10건이에요.</p>
"""

# 4 직군 고르기 — 순서 아님
NM4 = f"""
<h1 style="margin-top:48px;font-size:88px">할 줄 아는 것에서<br>직군을 골라요.</h1>
{submit("그림", "원화·일러스트 공고부터", True)}
{submit("글과 숫자", "기획 공고부터")}
{submit("코드", "프로그래밍 공고부터")}
{submit("3D 툴", "3D 모델링 공고부터")}
<p class="body" style="margin-top:48px">직군이 정해져야<br>낼 작업물이 정해져요.</p>
<p class="small" style="margin-top:auto;padding-bottom:40px">저희가 정리한 연결이에요.</p>
"""

# 5 준비 순서 — 실제 순서이므로 번호
NM5 = f"""
<h1 style="margin-top:48px;font-size:88px">준비 순서는<br>공고에서 거꾸로 짜요.</h1>
{step(1, "공고 5건 모으기", "경력이 신입이나 무관인 공고로", True)}
{step(2, "제출물·자격요건 옮겨 적기", "전공을 요구하는 공고는 여기서 걸러요")}
{step(3, "작업물 하나 끝내기", "여러 공고에 겹치는 문장을 보여 줄 것")}
{step(4, "공고에 다시 대 보기", "pdf나 URL처럼 공고가 정한 형식으로")}
<p class="small" style="margin-top:auto;padding-bottom:40px">순서는 저희가 권하는 거예요.</p>
"""

# 6 저장 + 상담 — 네이비 바탕
NM6 = f"""{DARK}
<h1 style="margin-top:36px;font-size:104px;letter-spacing:-4px">저장해 두고<br>공고 볼 때<br>꺼내 보세요.</h1>
<div style="margin-top:44px;width:260px;height:14px;background:{ORANGE}"></div>
<p class="lead" style="margin-top:44px">공고 한 건과 작업물을<br>그대로 가져오세요.</p>
<p class="body" style="margin-top:24px;color:{W70}">어느 직군에 가까운지,<br>무엇부터 채울지 같이 봐요.</p>
<div class="body" style="margin-top:36px;line-height:1.8">
<p>프로필 링크에서 <b style="color:{ORANGE}">상담 신청</b> &nbsp;<span class="small">1~2분</span></p>
<p>전화 042-716-7439 &nbsp;<span class="small">09:00~22:00</span></p>
<p>대전광역시 서구 대덕대로 179, 5층<br><span class="small">둔산동, 엠제이굿모닝어학원빌딩 501호</span></p>
</div>
"""

SETS = {
    "02": ("입시", "성적 0%, 포트폴리오 100%", [S1, S2, S3, S4, S5, S6]),
    "03": (K_CHIP, K_SERIES, [K1, K2, K3, K4, K5, K6, K7]),
    "04": (G_CHIP, G_SERIES, [G1, G2, G3, G4, G5, G6]),
    "05": (C_CHIP, C_SERIES, [C1, C2, C3, C4, C5, C6]),
    "06": (J_CHIP, J_SERIES, [J1, J2, J3, J4, J5, J6]),
    "07": (A_CHIP, A_SERIES, [A1, A2, A3, A4, A5, A6]),
    "08": (M_CHIP, M_SERIES, [M1, M2, M3, M4, M5, M6]),
    "09": (U_CHIP, U_SERIES, [U1, U2, U3, U4, U5, U6]),
    "10": (E_CHIP, E_SERIES, [E1, E2, E3, E4, E5, E6]),
    "11": (R_CHIP, R_SERIES, [R1, R2, R3, R4, R5, R6]),
    "12": (Q_CHIP, Q_SERIES, [Q1, Q2, Q3, Q4, Q5, Q6]),
    "13": (P_CHIP, P_SERIES, [P1, P2, P3, P4, P5, P6]),
    "14": (T_CHIP, T_SERIES, [T1, T2, T3, T4, T5, T6]),
    "15": (B_CHIP, B_SERIES, [B1, B2, B3, B4, B5, B6]),
    "16": (F_CHIP, F_SERIES, [F1, F2, F3, F4, F5, F6]),
    "17": (L_CHIP, L_SERIES, [L1, L2, L3, L4, L5, L6]),
    "18": (D_CHIP, D_SERIES, [D1, D2, D3, D4, D5, D6]),
    "19": (Z_CHIP, Z_SERIES, [Z1, Z2, Z3, Z4, Z5, Z6]),
    "20": (Y_CHIP, Y_SERIES, [Y1, Y2, Y3, Y4, Y5, Y6]),
    "21": (X_CHIP, X_SERIES, [X1, X2, X3, X4, X5, X6]),
    "22": (W_CHIP, W_SERIES, [W1, W2, W3, W4, W5, W6]),
    "23": (V_CHIP, V_SERIES, [V1, V2, V3, V4, V5, V6]),
    "24": (N_CHIP, N_SERIES, [N1, N2, N3, N4, N5, N6]),
    "25": (H_CHIP, H_SERIES, [H1, H2, H3, H4, H5, H6]),
    "26": (I_CHIP, I_SERIES, [I1, I2, I3, I4, I5, I6]),
    "27": (O_CHIP, O_SERIES, [O1, O2, O3, O4, O5, O6]),
    "28": (PL_CHIP, PL_SERIES, [PL1, PL2, PL3, PL4, PL5, PL6]),
    "29": (HB_CHIP, HB_SERIES, [HB1, HB2, HB3, HB4, HB5, HB6]),
    "30": (MD_CHIP, MD_SERIES, [MD1, MD2, MD3, MD4, MD5, MD6]),
    "31": (WT_CHIP, WT_SERIES, [WT1, WT2, WT3, WT4, WT5, WT6]),
    "32": (PD_CHIP, PD_SERIES, [PD1, PD2, PD3, PD4, PD5, PD6]),
    "33": (WN_CHIP, WN_SERIES, [WN1, WN2, WN3, WN4, WN5, WN6]),
    "34": (WA_CHIP, WA_SERIES, [WA1, WA2, WA3, WA4, WA5, WA6]),
    "35": (UB_CHIP, UB_SERIES, [UB1, UB2, UB3, UB4, UB5, UB6]),
    "36": (WS_CHIP, WS_SERIES, [WS1, WS2, WS3, WS4, WS5, WS6]),
    "37": (CD_CHIP, CD_SERIES, [CD1, CD2, CD3, CD4, CD5, CD6]),
    "38": (NM_CHIP, NM_SERIES, [NM1, NM2, NM3, NM4, NM5, NM6]),
}

if __name__ == "__main__":
    n = 0
    for key, (chip, series, slides) in SETS.items():
        for i, body in enumerate(slides, start=1):
            (SRC / f"v2_{key}_{i:02d}.html").write_text(frame(i, body, chip, series, len(slides)), encoding="utf-8")
            n += 1
    print("written", n)
