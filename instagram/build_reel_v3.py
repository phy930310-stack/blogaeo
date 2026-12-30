"""편집 릴스 v3 — 어두운 화면에 영상을 '창'으로 넣는 틀 (2026-12-11).

    python -X utf8 instagram/build_reel_v3.py 38 <원본 영상 경로>

2026-12-11 사용자 의견("디자인이 구리다")과 팀 직원이 만든 릴스(어두운 바탕 · 창 테두리 · 색 강조 · 진행 막대)를 보고 바꾼 틀.
build_reel.py(v2)는 원본을 화면 가득 깔고 네이비 띠를 덮었다. v3은 이렇게 다르다.
  1) 바탕은 어두운 남색 + 옅은 격자. 영상은 가운데 창(16:9) 안에서만 돈다 — 가로 영상(게임 플레이)을 자르지 않고 쓴다.
  2) 장면마다 위에 '// 꼬리표' + 두 줄 제목(색 강조 한 곳), 창 아래에 알약 표지 + 한두 줄 설명. 글자는 서서히 나타난다.
  3) 창 아래 진행 막대가 영상 길이만큼 찬다. 끝 화면은 상담 안내.
  4) 원본의 여러 구간을 이어 붙일 수 있다(cuts). 소리는 한 구간을 끊지 않고 쓴다(audio).
산출: instagram/reels/rNN_<slug>.mp4 (1080×1920, H.264 30fps + AAC). 겹침 원본 HTML은 instagram/reels/src/.
"""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "reels" / "src"
SRC.mkdir(parents=True, exist_ok=True)
FONT = "../../../.claude/skills/aeo-blog/assets/fonts"
LOGO = "../../assets/src/logo/SBS아카데미게임학원_White.png"
BG, INK, SUB = "#0A0F1E", "#F3F6FF", "rgba(243,246,255,.66)"
GREEN, BLUE, ORANGE = "#3BE38F", "#5CB3FF", "#FF7A45"
BOX = (40, 620, 1000, 562)   # 영상 창: x, y, w, h
BAR = (40, 1206, 1000, 8)    # 진행 막대 자리
TRACK = "0x1C2540"           # 막대가 아직 안 찬 자리의 색(바탕 캔버스)

CSS = f"""
@font-face{{font-family:P;src:url({FONT}/Pretendard-Regular.otf);font-weight:400}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-SemiBold.otf);font-weight:600}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-Bold.otf);font-weight:700}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-ExtraBold.otf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:transparent}}
.canvas{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:P;word-break:keep-all;color:{INK}}}
.bg{{position:absolute;left:0;top:0}}
.mono{{font-family:Consolas,'Cascadia Mono','D2Coding',P}}
.g{{color:{GREEN}}} .b{{color:{BLUE}}} .o{{color:{ORANGE}}}
.bar{{position:absolute;left:0;right:0;top:0;height:118px;padding:0 48px;display:flex;align-items:center;gap:14px;
  background:rgba(255,255,255,.045);border-bottom:2px solid rgba(255,255,255,.08);font-size:31px;font-weight:700;letter-spacing:-.4px}}
.bar i{{width:20px;height:20px;border-radius:50%}}
.bar b{{margin-left:14px;font-weight:700}}
.bar span{{margin-left:auto;display:flex;align-items:center;gap:10px;font-size:25px;color:{GREEN};letter-spacing:1px}}
.bar span i{{width:14px;height:14px;background:{GREEN}}}
.foot{{position:absolute;left:0;right:0;top:1540px;text-align:center;font-size:33px;font-weight:600;color:{SUB};letter-spacing:-.3px}}
.kick{{position:absolute;left:0;right:0;top:268px;text-align:center;font-size:38px;font-weight:600;color:{GREEN};letter-spacing:-.2px}}
h1{{position:absolute;left:30px;right:30px;top:330px;text-align:center;font-size:94px;line-height:1.16;font-weight:800;letter-spacing:-3.6px}}
.pillrow{{position:absolute;left:0;right:0;top:1262px;display:flex;justify-content:center}}
.pill{{padding:14px 40px 16px;border-radius:999px;font-size:42px;font-weight:800;letter-spacing:-.8px;color:#06121A}}
.pill.g{{background:{GREEN}}} .pill.b{{background:{BLUE}}} .pill.o{{background:{ORANGE}}}
.pill.line{{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.22);color:{INK};font-weight:700}}
.note{{position:absolute;left:60px;right:60px;top:1366px;text-align:center;font-size:43px;line-height:1.42;font-weight:600;letter-spacing:-.8px;color:{SUB}}}
.note b{{color:{INK};font-weight:700}}
.ring{{position:absolute;border:4px solid {BLUE};border-radius:12px;box-shadow:0 0 0 6px rgba(92,179,255,.22)}}
.end{{position:absolute;left:0;right:0;top:118px;bottom:0;display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:300px}}
.end .cmd{{font-size:36px;color:{GREEN};font-weight:600}}
.end h2{{margin-top:56px;font-size:104px;line-height:1.16;font-weight:800;letter-spacing:-4px}}
.end .lead{{margin-top:44px;font-size:46px;line-height:1.45;font-weight:600;color:{SUB};letter-spacing:-.8px}}
.end .cta{{margin-top:76px;padding:26px 60px 30px;border-radius:999px;background:{BLUE};color:#06121A;font-size:52px;font-weight:800;letter-spacing:-1.2px}}
.end .tel{{margin-top:44px;font-size:66px;font-weight:700;color:{GREEN};letter-spacing:1px}}
.end .nap{{margin-top:22px;font-size:36px;font-weight:600;color:{SUB}}}
.end img{{margin-top:70px;height:44px}}
"""


def bg(holes=True):
    x, y, w, h = BOX
    bx, by, bw, bh = BAR
    cut = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#000"/>'
           f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="4" fill="#000"/>') if holes else ""
    edge = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="none" stroke="rgba(92,179,255,.6)" stroke-width="3"/>' if holes else ""
    return f"""<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"><defs>
<pattern id="gr" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="rgba(255,255,255,.04)" stroke-width="2"/></pattern>
<radialGradient id="ga" cx="88%" cy="6%" r="62%"><stop offset="0" stop-color="#2243A8" stop-opacity=".8"/><stop offset="1" stop-color="#2243A8" stop-opacity="0"/></radialGradient>
<radialGradient id="gb" cx="4%" cy="80%" r="52%"><stop offset="0" stop-color="#0F7A5C" stop-opacity=".42"/><stop offset="1" stop-color="#0F7A5C" stop-opacity="0"/></radialGradient>
<mask id="m"><rect width="1080" height="1920" fill="#fff"/>{cut}</mask></defs>
<g mask="url(#m)"><rect width="1080" height="1920" fill="{BG}"/><rect width="1080" height="1920" fill="url(#ga)"/><rect width="1080" height="1920" fill="url(#gb)"/><rect width="1080" height="1920" fill="url(#gr)"/></g>{edge}</svg>"""


TOPBAR = ('<div class="bar"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i>'
          '<b>SBS아카데미게임학원 대전점</b><span class="mono"><i></i>PLAY</span></div>')


def chrome(foot):
    return bg() + TOPBAR + f'<div class="foot">{foot}</div>'


def scene(kick, title, pill, tone, note, extra=""):
    return (f'<div class="kick"><span class="mono">//</span> {kick}</div><h1>{title}</h1>'
            f'<div class="pillrow"><div class="pill {tone}">{pill}</div></div><p class="note">{note}</p>{extra}')


def endcard(cmd, h2, lead, cta, tel, nap):
    return (bg(False) + TOPBAR + f'<div class="end"><p class="cmd mono">{cmd}</p><h2>{h2}</h2><p class="lead">{lead}</p>'
            f'<div class="cta">{cta}</div><p class="tel mono">{tel}</p><p class="nap">{nap}</p><img src="{LOGO}" alt=""></div>')


def html(body):
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="canvas">{body}</div></body></html>'


# ---------- r38 게임 한 편, 끝까지 만들었나요? (2026-12-11) ----------
# 원본: 본사 유튜브 6P2yo035mw8 「청강대 합격생 … 수강생 포트폴리오 ②」(2024-12-31, 152초, 1920×1080, 슈팅 게임 플레이 영상).
#   수강생 이름·작품 이름은 화면 글자·캡션에 쓰지 않는다. 제목 화면(0~20초, 148초~)은 쓰지 않는다.
# 화면에서 직접 확인한 것(2026-12-11): 오른쪽 위 표시가 NORMAL 1/6 → 6/6으로 올라감, 6/6에서 큰 적과 위쪽 체력 막대,
#   끝나면 Score·High Score 창. 그 밖의 설명(제작 기간·사용 엔진 등)은 영상에 없어 쓰지 않는다.
# 더한 정보(원본에 없음): 2028학년도 전문대 수시 1차 원서접수 2027.9.20~10.8(전문대학포털 일정, 2026-12-10 확인 — posts/2026-12-10 글).
# 본사 인스타 대조는 하지 않았다(2024년 영상이라 2026-04 이후 릴스 목록 밖). 소리는 원본 24초부터 끊지 않고 쓴다(들어 보지는 못함).
R38 = dict(
    slug="게임-한-편-끝까지",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(24.0, 8),  # 원본에서 소리를 가져올 시작 초, 키울 dB(원본 평균 -29.9dB)
    cuts=[(24.0, 29.0), (42.0, 44.0), (58.5, 60.5), (86.0, 88.0), (110.0, 116.0), (142.4, 147.4), (78.0, 84.0), (138.0, 141.5)],
    scenes=[  # 이름, HTML, 시작, 끝(초)
        ("s1", scene("고2 겨울방학", '게임 한 편,<br><span class="g">끝까지</span> 만들었나요?', "▶ 합격생 포트폴리오 플레이 화면", "line",
                     "본사 채널에 올라온<br>청강대 게임 전공 합격생의 게임이에요."), 0.0, 5.0),
        ("s2", scene("화면 오른쪽 위 숫자", '<span class="b">1/6</span>에서 <span class="b">6/6</span>까지<br>단계가 이어져요', "01 여섯 단계", "b",
                     "한 판으로 끝나지 않고<br>다음 단계로 넘어가요.",
                     '<div class="ring" style="left:866px;top:632px;width:170px;height:44px"></div>'), 5.0, 11.0),
        ("s3", scene("마지막 단계", '보스전으로<br><span class="o">끝을 냈어요</span>', "02 보스전", "o",
                     "큰 적이 나오고<br>위쪽에 체력 막대가 떠요."), 11.0, 17.0),
        ("s4", scene("결과 화면", '점수와 최고 점수도<br><span class="g">남겨요</span>', "03 점수 기록", "g",
                     "끝나면 이번 점수와<br>최고 점수를 보여 줘요."), 17.0, 22.0),
        ("s5", scene("지금 고2라면", '원서 접수는<br><span class="o">2027년 9월 20일</span>부터', "2028학년도 전문대 수시 1차", "line",
                     "여기부터는 저희가 붙였어요.<br><b>방학에는 작은 게임 한 편을 끝내 봐요.</b>"), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --my-first-game", '겨울방학에<br><span class="g">한 편</span>만 끝내 봐요',
                        "만들던 게임, 그대로 가져오세요.<br>어디까지 끝낼지 같이 정해요.", "프로필 링크에서 상담 신청",
                        "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

R39 = dict(
    slug="이-게임-말로-설명되나요",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(14.0, -3),
    vf="eq=gamma=1.3",  # 원본 화면이 어두워 창 안에서 보이도록 밝기만 올림
    cuts=[(14.0, 19.0), (37.0, 43.0), (52.0, 57.0), (84.0, 87.0), (100.5, 103.5), (20.0, 26.0), (26.0, 29.5)],
    scenes=[
        ("s1", scene("포트폴리오·면접 전형", '이 게임,<br><span class="g">말로</span> 설명되나요?', "▶ 합격생 포트폴리오 플레이 화면", "line", "본사 채널에 올라온<br>청강대 합격생의 게임 포트폴리오예요."), 0.0, 5.0),
        ("s2", scene("능력치 창", '장비를 빼면<br>공격력 <span class="b">115 → 65</span>', "01 장비와 능력치", "b", "장비 하나에<br>공격력 50이 붙어 있어요.", '<div class="ring" style="left:134px;top:927px;width:124px;height:38px"></div>'), 5.0, 11.0),
        ("s3", scene("화면 위 가운데", '남은 시간이<br><span class="o">1초씩</span> 줄어요', "02 제한 시간", "o", "위쪽 가운데 시계가<br>05:58부터 내려가요.", '<div class="ring" style="left:484px;top:620px;width:112px;height:44px"></div>'), 11.0, 16.0),
        ("s4", scene("마지막 방", '보스 체력 <span class="g">5000</span>을<br>다 깎으면 끝나요', "03 보스전", "g", "체력 막대가 바닥나면<br>Game Clear가 떠요."), 16.0, 22.0),
        ("s5", scene("면접에서는", '면접은 1인당<br><span class="o">15분 내외</span>예요', "청강대 2027학년도 모집요강", "line", "여기부터는 저희가 붙였어요.<br><b>왜 그렇게 만들었는지 적어 둬요.</b>"), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --explain-my-game", '만든 게임,<br><span class="g">말로</span> 꺼내 봐요', "포트폴리오를 가져오세요.<br>어디까지 설명되는지 같이 봐요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

# ---------- r40 게임, 팀으로 만들어 봤나요? (2026-12-14) ----------
# 원본: 본사 유튜브 vUK1-Tyj2Uw 「"딱 30일! 팀원들과 함께 만든 2D 로그라이크 게임의 결과는?"」(2025-04-16, 670초, 1920×1080).
#   대전점 홈페이지 포트폴리오(팀프로젝트)에 걸려 있는 영상. 작품 이름·제목 화면(0~8초, 655초~)은 쓰지 않는다.
# 화면에서 직접 확인한 것(2026-12-14): '나레이션' 이름표가 붙은 대화 창, 달밤 바다·노을·구름 놀이공원·회전목마·검은 구멍 배경,
#   몬스터 머리 위 작은 체력 막대, 보스 장면에서 화면 위쪽 빨간 막대, 왼쪽 아래 초상화·체력·스킬 아이콘.
#   '30일'·'팀원들과 함께'는 영상 제목에 적힌 말이다. 팀 인원·역할 분담은 영상에 없어 쓰지 않는다.
# 더한 정보(원본에 없음): 팀 작품을 낼 때 내가 맡은 부분을 적어 두라는 것 — 저희가 권하는 준비라고 밝힌다.
# 본사 인스타 대조: 유튜브 게시일(2025-04-16)이 본사 릴스가 없던 기간(2024-11-16~2025-07-10) 안이다. 소리는 원본 297초부터 끊지 않고 쓴다(들어 보지는 못함).
R40 = dict(
    slug="게임-팀으로-만들어-봤나요",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(297.0, 3),  # 이 구간 평균 -27.5dB
    cuts=[(297.0, 302.0), (14.0, 20.0), (120.0, 122.0), (213.0, 215.0), (411.0, 413.0), (526.0, 531.0), (255.0, 261.0), (343.0, 346.5)],
    scenes=[
        ("s1", scene("팀 프로젝트", '게임, <span class="g">팀으로</span><br>만들어 봤나요?', "▶ 30일 팀 프로젝트 플레이 화면", "line", "본사 채널에 올라온<br>팀 프로젝트 2D 게임이에요."), 0.0, 5.0),
        ("s2", scene("시작 장면", '이야기는<br><span class="b">대화 창</span>으로 열어요', "01 대화 장면", "b", "'나레이션' 이름표 아래로<br>글이 이어져요.", '<div class="ring" style="left:230px;top:953px;width:126px;height:46px"></div>'), 5.0, 11.0),
        ("s3", scene("스테이지", '배경이<br><span class="o">계속 바뀌어요</span>', "02 달밤 · 노을 · 놀이공원", "o", "몬스터 머리 위에도<br>체력 막대가 떠요."), 11.0, 17.0),
        ("s4", scene("보스전", '보스가 나오면<br>위에 <span class="g">빨간 막대</span>', "03 보스전", "g", "화면 맨 위에<br>긴 막대가 하나 더 떠요.", '<div class="ring" style="left:126px;top:642px;width:700px;height:34px"></div>'), 17.0, 22.0),
        ("s5", scene("팀 작품을 낼 때는", '<span class="o">내가 맡은 부분</span>을<br>적어 둬요', "저희가 권하는 준비", "line", "여기부터는 저희가 붙였어요.<br><b>그림인지, 코드인지, 기획인지요.</b>"), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --with-team", '만들던 게임,<br><span class="g">같이</span> 봐요', "혼자 만든 것도, 같이 만든 것도 좋아요.<br>어디부터 손볼지 같이 정해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

# ---------- r41 포폴 영상, 플레이만 찍었나요? (2026-12-15) ----------
# 원본: 본사 유튜브 hsJSIDy48G0 「"이게 고등학생이 만든 작품이라고? 청강대 합격 게임 포트폴리오 전격 공개!"」(2025-04-08, 363초, 1280×720,
#   가운데 4:3 게임 화면 + 아래 설명 자막). 작품 이름이 보이는 제목 화면(0~8초, 250~255초, 355초~)은 쓰지 않는다. 수강생 이름·작품 이름 미기재.
# 화면 자막에서 직접 읽은 것(2026-12-15, 1초 간격으로 자막 띠를 잘라 확인):
#   45~47초 "멸치 : 플레이어 방향을 바라보며 나옵니다. 5마리씩 무리 지어 다닙니다." / 52~54초 "70초마다 보스 경고 팝업이 뜨며 잠시 후 보스가 등장합니다."
#   55~58초 "보스전 시에는 BGM이 변경되며 스크롤이 멈춥니다." / 91~92초 "스코어 6500점 돌파 시 스테이지 2로 넘어갑니다."
#   93~95초 "스테이지를 넘어가면 BGM이 교체되며 배경 이미지가 달라집니다."
# 더한 정보(원본에 없음): 청강대 2027학년도 모집요강 p.40 포트폴리오 구성 — 게임 프로그래밍 유형은 핵심 소스 코드와 기술 명세서(2026-12-12 메인이 요강 쪽을 직접 읽음).
#   이 작품이 어느 유형으로 제출됐는지는 영상에 없어 말하지 않는다.
# 본사 인스타 대조: 유튜브 게시일(2025-04-08)이 본사 릴스가 없던 기간(2024-11-16~2025-07-10) 안이다. 소리는 원본 43초부터 끊지 않고 쓴다(평균 -12.4dB, 들어 보지는 못함).
R41 = dict(
    slug="포폴-영상-플레이만-찍었나요",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(43.0, -4),
    cuts=[(146.0, 151.0), (43.0, 49.0), (52.0, 58.0), (90.5, 95.5), (236.0, 242.0), (328.0, 331.5)],
    scenes=[
        ("s1", scene("게임 포트폴리오 영상", '포폴 영상,<br><span class="g">플레이만</span> 찍었나요?', "▶ 합격생 포트폴리오 설명 영상", "line", "본사 채널에 올라온<br>청강대 합격생의 게임이에요."), 0.0, 5.0),
        ("s2", scene("화면 아래 자막", '몬스터마다<br><span class="b">움직임</span>을 적었어요', "01 몬스터 설명", "b", "'5마리씩 무리 지어 다닙니다'처럼<br>한 줄씩 붙였어요.", '<div class="ring" style="left:150px;top:1116px;width:780px;height:64px"></div>'), 5.0, 11.0),
        ("s3", scene("보스 규칙", '보스는 <span class="o">70초</span>마다<br>나와요', "02 보스 등장", "o", "경고 팝업이 먼저 뜨고<br>보스전에는 스크롤이 멈춘대요.", '<div class="ring" style="left:150px;top:1116px;width:780px;height:64px"></div>'), 11.0, 17.0),
        ("s4", scene("스테이지 조건", '<span class="g">6500점</span>을 넘기면<br>스테이지 2', "03 넘어가는 조건", "g", "넘어가면 음악과<br>배경이 바뀐다고 적었어요.", '<div class="ring" style="left:150px;top:1116px;width:780px;height:64px"></div>'), 17.0, 22.0),
        ("s5", scene("청강대 2027학년도 요강", '프로그래밍 유형은<br><span class="o">기술 명세서</span>도 내요', "핵심 소스 코드 + 기술 명세서", "line", "여기부터는 저희가 붙였어요.<br><b>규칙을 글로 적어 두면 재료가 돼요.</b>"), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --write-the-rules", '만든 게임,<br><span class="g">규칙</span>부터 적어 봐요', "만들던 게임을 가져오세요.<br>뭘 적어 둘지 같이 정해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

# r42 「조작법, 게임이 알려 주나요?」 (2026-12-17)
# 원본: 본사 유튜브 BsAXVS2iosc(2025-04-28, 136초, 1280×720, 청강대 합격 게임 포트폴리오 플레이 영상). 2D 액션 게임 플레이 중에
#   조작을 알려 주는 설명 창이 세 번 뜬다. 확대해서 직접 읽은 글자:
#   12.5~15초 '렛지 그랩' "용사가 절벽의 끝부분을 잡아 올라갈 수 있게 해준다. 잡은상태+W:위로 올라가기 / 잡은상태+S:아래로 내려가기"
#   25.5~28.5초 '대쉬,구르기' "용사는 순간적인 힘을 통해 짧은 시간 동안 빠르게 움직일 수 있습니다. Shift: 대쉬,구르기"
#   36초쯤(1초 남짓) '패링,균형시스템' "용사는 적에게 공격,막기로 적의 균형을 무너뜨릴수있다. 무너진 적의 균형은 적의 목숨을 앗아간다. LMB:공격"
#   패링 창 바로 뒤(37초~)에 첫 보스 체력 바가 뜬다. 작품 이름이 보이는 제목 화면(0~5초)과 끝 인사 화면(114초~)은 쓰지 않는다.
# 더한 정보: 청강대 2027학년도 요강의 면접 개요 "제출서류를 바탕으로 한 1인당 15분 내외 인터뷰"(12-12 글 보고서에서 확인한 값).
#   '설명이 게임 안에 있으면…'은 저희 의견이라고 밝힌다. 이 작품이 어느 전형으로 제출됐는지는 영상에 없어 말하지 않는다.
# 본사 인스타 대조: 유튜브 게시일(2025-04-28)이 본사 릴스가 없던 기간(2024-11-16~2025-07-10) 안이다. 소리는 원본 36초부터 끊지 않고 쓴다(평균 -18.4dB, 들어 보지는 못함).
R42 = dict(
    slug="조작법-게임이-알려-주나요",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(36.0, 0),
    cuts=[(54.0, 59.0), (11.0, 17.0), (24.0, 30.0), (35.0, 40.0), (44.0, 50.0), (97.0, 100.5)],
    scenes=[
        ("s1", scene("게임 포트폴리오 영상", '조작법,<br>게임이 <span class="g">알려 주나요?</span>', "▶ 합격생 포트폴리오 플레이 영상", "line", "본사 채널에 올라온<br>청강대 합격생의 게임이에요."), 0.0, 5.0),
        ("s2", scene("게임 안 설명 창", '<span class="b">렛지 그랩</span>,<br>창이 떠서 알려 줘요', "01 절벽 잡고 오르기", "b", "'절벽의 끝부분을 잡아<br>올라갈 수 있게 해준다'고 적었어요."), 5.0, 11.0),
        ("s3", scene("누를 키", '누를 키도<br>적었어요: <span class="o">Shift</span>', "02 대쉬·구르기", "o", "설명 아래에 'Shift: 대쉬, 구르기'<br>한 줄이 붙어 있어요."), 11.0, 17.0),
        ("s4", scene("보스 직전", '<span class="g">패링</span>은<br>보스 앞에서 알려 줘요', "03 패링·균형 시스템", "g", "'공격, 막기로 적의 균형을<br>무너뜨릴 수 있다'고 적었어요."), 17.0, 22.0),
        ("s5", scene("청강대 2027학년도 요강", '면접은 1인당<br><span class="o">15분 내외</span>예요', "제출서류를 바탕으로 한 인터뷰", "line", "여기부터는 저희가 붙였어요.<br><b>설명이 게임 안에 있으면 영상만 봐도 읽혀요.</b>"), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --add-tutorial", '만든 게임,<br><span class="g">설명</span>도 넣어 봐요', "만들던 게임을 가져오세요.<br>뭘 더 넣을지 같이 정해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

# r43 「국비 수강생은 뭘 만들었을까요?」 (2026-12-18)
# 원본: 본사 유튜브 KybSUxsMoyM(2025-08-27, 309초, 1280×720, 제목 '국비지원 수강생 … 포트폴리오'). 유니티로 만든 멀티플레이 레이싱 게임을
#   화면 아래 자막으로 설명하는 영상. 1초 간격으로 잘라 직접 읽은 자막:
#   4~10초 "Photon Fusion 2를 사용하여 다양한 플레이어 간의 동기화와 / 실시간 상호작용을 하는 레이싱 게임을 만들었습니다."
#   150~154초 "이를 통해 유니티의 휠 콜라이더를 활용한 / 실제와 유사한 물리 기반의 주행감을 구현했습니다."
#   217~223초 "차량 데이터는 무게, 기어비, 엔진 토크, 바퀴의 마찰 값 등 / 다양한 물리 설정과 그 변화율, 서스펜션 설정 등을 포함합니다."(화면은 스프레드시트)
#   작품 이름이 보이는 제목 화면(0~3초, 304초~)은 쓰지 않는다. 수강생 이름은 영상 제목에만 있고 화면·캡션에 쓰지 않는다. 지점 표시는 6초 간격 화면과 설명란에서 찾지 못했다.
# 더한 정보: 대전점 국비 과정 중 게임프로그래밍은 유니티 기준(brand/profile.md), 국비 안내 순서 '상담 → 과정 확인 → 카드 신청'.
# 본사 인스타 대조: 유튜브 게시일(2025-08-27) 앞뒤 하루(08-26~08-28)에 본사 릴스 게시가 없다(_workspace/hq_lists 2026-12-05 수집분, 날짜로만 대조).
#   소리는 원본 86초부터 끊지 않고 쓴다(배경음악, earshot describe: Music 0.81·말소리 없음, 평균 -17.2dB, 들어 보지는 못함).
R43 = dict(
    slug="국비-수강생은-뭘-만들었을까요",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(86.0, 0),
    # 대기실 화면 왼쪽 위의 작품 로고와 스프레드시트 위쪽의 브라우저 주소 줄이 보이지 않게 두 구간은 잘라서 쓴다.
    cuts=[(89.5, 94.5), (4.0, 10.0, "crop=iw*0.84:ih*0.84:iw*0.16:ih*0.16"), (149.5, 155.5),
          (216.5, 221.5, "crop=iw*0.8:ih*0.8:iw*0.1:ih*0.2"), (120.0, 126.0), (239.0, 242.5)],
    scenes=[
        ("s1", scene("국비지원 수강생 포트폴리오", '국비 수강생은<br>뭘 <span class="g">만들었을까요?</span>', "▶ 포트폴리오 설명 영상", "line", "본사 채널에 올라온<br>수강생의 레이싱 게임이에요."), 0.0, 5.0),
        ("s2", scene("게임 소개 자막", '<span class="b">여럿이 같이</span><br>달리는 레이싱이에요', "01 실시간 멀티플레이", "b", "'실시간 상호작용을 하는<br>레이싱 게임'이라고 소개해요."), 5.0, 11.0),
        ("s3", scene("주행감", '<span class="o">실제 차처럼</span><br>달리게 만들었어요', "02 물리 기반 주행", "o", "유니티의 휠 콜라이더로<br>주행감을 구현했다고 적었어요."), 11.0, 17.0),
        ("s4", scene("차량 데이터", '차 성능은<br><span class="g">표</span>로 정리했어요', "03 무게·기어비·엔진 토크", "g", "바퀴의 마찰 값과<br>서스펜션 설정도 들어 있어요."), 17.0, 22.0),
        ("s5", scene("여기부터는 저희 이야기", '대전점 국비 과정도<br><span class="o">유니티</span>로 배워요', "게임프로그래밍(유니티)", "line", "<b>국비는 상담이 먼저예요.</b><br>카드 신청은 그다음에 하세요."), 22.0, 28.0),
    ],
    end=("end", endcard("$ ./start --ask-first", '국비 과정,<br><span class="g">상담</span>부터 받아요', "만들고 싶은 게임을 들려주세요.<br>맞는 과정을 같이 찾아요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 28.0, 31.5),
)

# r44 「게임 한 판이 통째로 들어 있어요」(청강대 합격 포트폴리오) (2026-12-20)
# 원본: 본사 유튜브 9RvXVqjAYDk(2024-12-31, 231초, 1920×1080, 제목 '청강대 합격생 … 수강생 포트폴리오 ①'). 해설 자막 없이
#   2D 액션 게임을 처음부터 플레이하는 영상. 1초 간격으로 잘라 화면 글자를 직접 읽음:
#   2~5초 '환경 설정' 창, 탭 '그래픽 / 오디오 / 키 설정'(키 설정에 '…으로 이동하기' 줄과 키 칸)
#   220~226초 'LV. 7' 능력치 창(HP·EXP·ATK·DEF, '무기 : 소울', '장갑 : 레드 글러브', '방어구 : 위스커 실드')과 오른쪽 가방 칸
#   132~137초 'SHOP' 창(무기마다 가격과 '구매', 오른쪽은 '판매', 아래 '상점 나가기')
#   194~200초 보스 이름 줄과 체력 막대('…/ 5000'), 122~126초 'DEFEAT' '마을로 이동하기'(쓰지 않음)
#   작품 이름이 보이는 제목 화면(0~1초, 6~7초, 42초)과 작품 이름이 적힌 스킬 창(44초 등)은 쓰지 않는다. 수강생 이름은 영상 제목에만 있다.
#   지점 표시는 영상 설명란·화면에서 찾지 못해 말하지 않는다. 그림을 수강생이 직접 그렸는지, 어떤 엔진인지도 영상에 없어 말하지 않는다.
# 더한 정보: '메뉴부터 보스까지 이어지면 영상만 봐도 완성작으로 읽힌다'는 저희 의견이라고 밝힌다. 성적이 낮아도 포트폴리오&면접 전형(brand/profile.md).
# 본사 인스타 대조: 유튜브 게시일(2024-12-31)이 본사 릴스가 없던 기간(2024-11-16~2025-07-10) 안이다(2026-12-05 수집 목록, 날짜로만 대조).
#   처음 고른 xDMgwfDECGU(2026-02-09 게시)는 같은 날·다음 날 본사 릴스가 있어 뺐다.
#   소리는 원본 72초부터 끊지 않고 쓴다(효과음·배경음, 구간 평균 -28.6dB·최대 -13.5dB → 10dB 키움, 들어 보지는 못함).
R44 = dict(
    slug="합격-포트폴리오-게임-한-판",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(72.0, 10),
    cuts=[(72.0, 77.0), (2.0, 5.8), (220.0, 226.0), (132.0, 137.0), (194.0, 200.0), (148.0, 153.0), (160.0, 163.5)],
    scenes=[
        ("s1", scene("청강대 합격 포트폴리오", '게임 <span class="g">한 판</span>이<br>통째로 들어 있어요', "▶ 합격생 포트폴리오 플레이 영상", "line", "본사 채널에 올라온<br>청강대 합격생의 게임이에요."), 0.0, 5.0),
        ("s2", scene("시작 화면", '시작 전에<br><span class="b">환경 설정</span>부터', "01 그래픽·오디오·키 설정", "b", "키 설정 탭에서<br>이동 키를 바꿀 수 있어요."), 5.0, 8.8),
        ("s3", scene("능력치 창", '싸우면 <span class="o">레벨</span>이<br>올라가요', "02 능력치·장비 창", "o", "레벨 7 창에 무기, 장갑,<br>방어구가 따로 적혀 있어요."), 8.8, 14.8),
        ("s4", scene("마을", '<span class="g">상점</span>에서<br>무기를 사고 팔아요', "03 구매·판매", "g", "무기마다 가격이 붙어 있고<br>가진 물건은 팔 수 있어요."), 14.8, 19.8),
        ("s5", scene("마지막 구역", '끝에는<br><span class="o">보스</span>가 기다려요', "04 보스 체력 막대", "o", "이름과 체력 막대가<br>화면 위에 떠요."), 19.8, 25.8),
        ("s6", scene("여기부터는 저희 이야기", '메뉴부터 보스까지<br><span class="g">이어져</span> 있었어요', "처음부터 끝까지 한 판", "line", "<b>끝까지 해 볼 수 있으면</b><br>영상만 봐도 완성작으로 읽혀요."), 25.8, 30.8),
    ],
    end=("end", endcard("$ ./start --play-through", '만들던 게임,<br><span class="g">한 판</span>으로 묶어 봐요', "성적이 낮아도 포트폴리오로 갈 길이 있어요.<br>만든 걸 가져오면 같이 봐요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 30.8, 34.3),
)

R45 = dict(
    slug="유니티-포트폴리오-코드까지-설명",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(72.0, 3),  # 원본 72~107초 평균 -27.5dB, 최대 -3.5dB
    # 아래쪽 자막 띠와 녹화 프로그램 워터마크가 보이지 않게 모든 구간의 아래 16%를 잘라 쓴다. 0~7초(수강생 이름 자막)는 쓰지 않는다.
    cuts=[(72.0, 77.0, "crop=iw:ih*0.84:0:0"), (78.0, 83.0, "crop=iw:ih*0.84:0:0"), (86.0, 92.0, "crop=iw:ih*0.84:0:0"), (92.0, 97.0, "crop=iw:ih*0.84:0:0"), (115.0, 120.0, "crop=iw:ih*0.84:0:0"), (366.0, 371.0, "crop=iw:ih*0.84:0:0"), (432.0, 435.5, "crop=iw:ih*0.84:0:0")],
    scenes=[
        ("s1", scene("유니티 3D 포트폴리오", '만든 기능을<br><span class="g">자막으로</span> 설명했어요', "▶ 수강생 포트폴리오 플레이 영상", "line", "본사 채널에 올라온 게임 프로그래밍<br>과정 수강생의 3D RPG예요."), 0.0, 5.0),
        ("s2", scene("1스테이지", '가까이 가면<br>몬스터가 <span class="o">쫓아와요</span>', "01 감지 범위 · 추적", "o", "일정 범위 안에 들어오면<br>쫓아가게 구현했다고 적었어요."), 5.0, 10.0),
        ("s3", scene("몬스터 다시 나오기", '미리 만들어 두고<br><span class="g">다시 꺼내</span> 써요', "02 오브젝트 풀링", "g", "정해 둔 수만큼 미리 만들고<br>죽으면 껐다가 다른 곳에 다시 켜요."), 10.0, 16.0),
        ("s4", scene("근접 공격", '때리는 범위는<br><span class="b">상자</span>로 정해요', "03 OverlapBox 공격 판정", "b", "공격 동작 때 범위 안에 있는<br>적에게만 데미지가 들어가요."), 16.0, 21.0),
        ("s5", scene("성장", '경험치가 차면<br><span class="o">레벨업</span>', "04 스탯 포인트 · 스킬 해금", "o", "레벨 3과 6에서<br>스킬이 하나씩 열려요."), 21.0, 26.0),
        ("s6", scene("여기부터는 저희 이야기", '<span class="g">어떻게 짰는지</span>까지<br>보여 줬어요', "보여 주기 + 설명", "line", "신입 공고 8건 중 4건이<br><b>직접 짠 부분을 적어 달라</b>고 했어요."), 26.0, 31.0),
    ],
    end=("end", endcard("$ ./build --explain", '만든 게임,<br><span class="g">설명</span>까지 붙여 봐요', "코드 설명이 막막하면<br>만든 걸 가져오세요. 같이 정리해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 31.0, 34.5),
)

R46 = dict(
    slug="언리얼-포트폴리오-혼자-3달",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(200.0, 3),  # 원본 200~240초 평균 -24.3dB, 최대 -3.7dB
    # 본사 유튜브 qzYWEuSY30M(2024-06-28, 게임 클라이언트 지원 수강생의 언리얼 5 액션 게임 포트폴리오, 앞뒤 하루 본사 릴스 없음).
    # 아래쪽 자막 띠가 보이지 않게 모든 구간의 아래 20%를 잘라 쓴다. 6~18초(수강생 이름이 든 소개 문구)는 쓰지 않는다.
    cuts=[(204.0, 209.0, "crop=iw:ih*0.8:0:0"), (28.5, 34.5, "crop=iw:ih*0.8:0:0"), (64.0, 70.0, "crop=iw:ih*0.8:0:0"), (88.0, 94.0, "crop=iw:ih*0.8:0:0"), (306.0, 312.0, "crop=iw:ih*0.8:0:0"), (429.0, 434.0, "crop=iw:ih*0.8:0:0"), (414.0, 417.5, "crop=iw:ih*0.8:0:0")],
    scenes=[
        ("s1", scene("언리얼 5 포트폴리오", '혼자 3달,<br><span class="g">C++</span>로 만든 액션 게임', "▶ 수강생 포트폴리오 플레이 영상", "line", "본사 채널에 올라온 수강생 포트폴리오예요.<br>C++와 블루프린트로 혼자 만들었대요."), 0.0, 5.0),
        ("s2", scene("조작", '구르기도<br><span class="o">직접</span> 짰어요', "01 Timeline · Lerp 구르기", "o", "더블 점프는 LaunchCharacter로<br>구현했다고 적었어요."), 5.0, 11.0),
        ("s3", scene("공격 판정", '범위 안, 그리고<br><span class="g">각도 안</span>이면 맞아요', "02 OverlapMultiByChannel", "g", "반경 안의 대상을 찾은 뒤<br>공격 각도 안에 있을 때만 처리해요."), 11.0, 17.0),
        ("s4", scene("적 AI", '공격·방어·배회 중<br><span class="b">하나를 골라요</span>', "03 랜덤 행동 · EQS 이동", "b", "배회할 때는 EQS로<br>플레이어 주위를 돌아요."), 17.0, 23.0),
        ("s5", scene("보스", '근거리 4개,<br>원거리 <span class="o">2개</span> 패턴', "04 거리에 따라 다른 공격", "o", "멀어지면 투사체를 날리고<br>돌진해서 밀쳐 내요."), 23.0, 29.0),
        ("s6", scene("여기부터는 저희 이야기", '<span class="g">최적화</span>까지<br>보여 줬어요', "HLOD · LOD 레벨", "line", "언리얼 신입 공고 4건 중 3건이<br><b>최적화</b>를 적었어요."), 29.0, 34.0),
    ],
    end=("end", endcard("$ ./build --cpp", '만든 게임,<br><span class="g">C++</span>로 설명해 봐요', "블루프린트로 만든 것도 가져오세요.<br>어디부터 옮길지 같이 정해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 34.0, 37.5),
)

R47 = dict(
    slug="국비-수강생이-만든-드래곤",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(462.0, 3),  # 원본 460~500초 평균 -23.0dB, 최대 -0.3dB
    # 본사 유튜브 azpvxeTg-Ms(2025-08-27, 국비지원 수강생의 유니티 3D RPG 포트폴리오, 앞뒤 하루 본사 릴스 없음).
    # 아래쪽 자막 띠가 보이지 않게 모든 구간의 아래 20%를 잘라 쓴다. 0~3초(수강생 이름이 든 인사)와 시작 화면은 쓰지 않는다.
    cuts=[(513.0, 518.0, "crop=iw:ih*0.8:0:0"), (468.5, 474.5, "crop=iw:ih*0.8:0:0"), (486.5, 492.5, "crop=iw:ih*0.8:0:0"), (164.0, 170.0, "crop=iw:ih*0.8:0:0"), (585.0, 591.0, "crop=iw:ih*0.8:0:0"), (518.0, 523.0, "crop=iw:ih*0.8:0:0"), (523.0, 526.5, "crop=iw:ih*0.8:0:0")],
    scenes=[
        ("s1", scene("유니티 3D RPG", '국비 수강생이<br><span class="g">드래곤</span>까지 만들었어요', "▶ 수강생 포트폴리오 플레이 영상", "line", "본사 채널에 올라온<br>국비지원 수강생 포트폴리오예요."), 0.0, 5.0),
        ("s2", scene("드래곤 스킬 6개", '맞을 자리가<br><span class="o">먼저</span> 보여요', "01 Shader · 내적 판정", "o", "시간에 따라 범위가 차오르고<br>삼각형 안에 있으면 맞아요."), 5.0, 11.0),
        ("s3", scene("드래곤 스킬", '돌에 맞으면<br><span class="b">못 움직여요</span>', "02 랜덤 위치 소환 · 스턴", "b", "드래곤 주변 아무 데나 돌이 떨어져요.<br>맞으면 스턴에 걸려요."), 11.0, 17.0),
        ("s4", scene("장비 강화", '강화 연출도<br><span class="o">직접</span> 넣었어요', "03 파티클 카메라 · RenderTexture", "o", "파티클만 찍는 카메라를 따로 두고<br>UI 위에 띄웠다고 적었어요."), 17.0, 23.0),
        ("s5", scene("자동사냥", '가까운 몬스터를<br><span class="g">알아서</span> 찾아가요', "04 Auto 버튼", "g", "스킬이 모두 쿨타임이면<br>기본 공격으로 넘어가요."), 23.0, 29.0),
        ("s6", scene("여기부터는 저희 이야기", '<span class="g">어떻게 짰는지</span><br>적어 뒀어요', "기능마다 구현 방법 자막", "line", "유니티 신입 공고 8건 중 4건이<br><b>직접 짠 부분</b>을 밝혀 달라고 했어요."), 29.0, 34.0),
    ],
    end=("end", endcard("$ ./build --unity", '만들고 싶은 게임,<br><span class="g">상담</span>에서 말해 줘요', "국비 과정은 상담에서 먼저 확인하고<br>그다음에 카드를 신청해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 34.0, 37.5),
)

R48 = dict(
    slug="게임-하나에-여섯-명",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(456.0, 2),  # 원본 게임 소리 평균 -19.5dB, 최대 -3.1dB
    # 본사 유튜브 apNdCE3XZRk(2025-04-07, 수강생 팀 프로젝트 발표, 본사 릴스가 없던 2024-11-16~2025-07-10 기간).
    # 팀원 이름이 든 첫 장(8~36초)은 쓰지 않는다. 팀 구성(기획 2·프로그램 2·디자인 2)은 그 장의 표에서 직접 읽음.
    cuts=[(466.0, 470.5), (140.0, 145.5), (185.0, 188.0, "crop=1368:768:277:239"), (262.0, 265.0), (444.0, 449.5), (679.0, 684.5), (270.0, 275.0)],
    scenes=[
        ("s1", scene("수강생 팀 프로젝트", '게임 하나에<br><span class="g">여섯 명</span>이 붙었어요', "기획 2 · 프로그램 2 · 디자인 2", "line", "본사 채널에 올라온<br>수강생 팀의 디펜스 게임이에요."), 0.0, 4.5),
        ("s2", scene("기획", '기획은 <span class="o">규칙</span>부터<br>정리했어요', "01 전투 플로우 문서", "o", "던전을 고르고, 싸우고, 용병을 풀고,<br>영웅을 키우는 순서예요."), 4.5, 10.0),
        ("s3", scene("화면", '문서 속 그림이<br><span class="b">진짜 게임</span>이 됐어요', "02 기획서 화면 → 플레이 화면", "b", "골드, 웨이브, 용병 칸 자리가<br>거의 그대로 들어갔어요."), 10.0, 16.0),
        ("s4", scene("숫자", '용병마다 <span class="o">숫자</span>를<br>다르게 줬어요', "03 용병 능력치", "o", "성기사는 공격력 60에 공격 속도 3,<br>정령술사는 30에 6이에요."), 16.0, 21.5),
        ("s5", scene("다른 팀", '<span class="g">탄막</span>을 피하는<br>게임도 나왔어요', "04 보스전", "g", "발표 자료를 보면 4~6주차에<br>플레이되는 상태까지 만들었대요."), 21.5, 27.0),
        ("s6", scene("여기부터는 저희 이야기", '이 여섯 자리 중<br><span class="g">나는 어디</span>일까요?', "기획 · 그래픽 · 프로그래밍", "line", "대전점에도 세 분야 과정이<br>모두 있어요."), 27.0, 32.0),
    ],
    end=("end", endcard("$ ./team --join", '어느 자리가 맞는지<br><span class="g">상담</span>에서 골라요', "좋아하는 게임 이야기부터 해도 돼요.<br>하고 싶은 일을 같이 찾아요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 32.0, 35.5),
)

_R49 = "crop=iw*0.89:ih*0.89:iw*0.11:0"  # 왼쪽 아래 팀 이름(사람 이름이 섞임)을 잘라 냄
_R49B = "crop=iw*0.83:ih*0.83:iw*0.17:0"  # 원본 자막까지 잘라 냄
R49 = dict(
    slug="고등학생이-한-달-만에-만든-게임",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(150.0, 3),  # 원본 소리 평균 -21.6dB, 최대 -7.4dB
    # 본사 유튜브 -j-BRDPuPlQ(2026-03-04, 고등부 게임 개발반 프로젝트). '한 달'·'고등부'는 영상 제목 기준.
    # 본사 릴스 2026-02-25~05-19 설명 83건을 읽어 같은 영상이 없음을 확인(2026-12-26).
    cuts=[(560.0, 564.5, _R49), (91.5, 94.0, _R49B), (94.6, 97.0, _R49B), (144.5, 147.5, _R49), (154.6, 157.6, _R49), (168.8, 171.3, _R49), (535.4, 538.5, _R49), (309.0, 314.0, _R49 + ",eq=gamma=1.5"), (407.5, 413.0, _R49)],
    scenes=[
        ("s1", scene("고등부 게임 개발반", '고등학생이 <span class="g">한 달</span><br>만에 만들었어요', "네 팀이 만든 게임 네 개", "line", "본사 채널에 올라온<br>고등부 수강생 프로젝트예요."), 0.0, 4.5),
        ("s2", scene("첫 번째 팀", '검사와 마법사가<br><span class="g">마을</span>을 지켜요', "01 몰려오는 몬스터 막기", "g", "위쪽에 시간이 흐르고<br>몬스터가 사방에서 와요."), 4.5, 9.4),
        ("s3", scene("두 번째 팀", '대화창도 <span class="b">상점</span>도<br>직접 넣었어요', "02 돈을 모아 장비 갖추기", "b", "물건을 고르면<br>값과 설명이 같이 떠요."), 9.4, 15.4),
        ("s4", scene("두 팀이 똑같이 넣은 것", '맞을 자리를<br><span class="o">빨갛게</span> 알려 줘요', "03 공격 범위 표시", "o", "보스가 때리기 전에<br>피할 시간을 줘요."), 15.4, 21.0),
        ("s5", scene("세 번째 팀", '<span class="b">3D 액션</span>까지<br>해 본 팀도 있어요', "04 커다란 기계 보스전", "b", "칼을 든 주인공이 구르고 피하며<br>보스와 싸워요."), 21.0, 26.0),
        ("s6", scene("여기부터는 저희 이야기", '이번 방학, 첫 게임은<br><span class="g">작게</span> 만들어요', "스테이지 하나, 적 하나부터", "line", "끝까지 만들어 본 게임 하나가<br>다음 준비의 출발점이 돼요."), 26.0, 31.5),
    ],
    end=("end", endcard("$ ./first-game --start", '무엇부터 만들지<br><span class="g">상담</span>에서 정해요', "좋아하는 게임 이야기부터 해도 돼요.<br>방학에 할 수 있는 만큼 나눠 봐요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 31.5, 35.0),
)

_R50 = "crop=iw*0.86:ih*0.86:iw*0.14:0"  # 아래 자막 띠를 잘라 냄
_R50B = "crop=iw*0.7:ih*0.7:iw*0.165:ih*0.165"  # 결과 화면: 위 시간 글자와 아래 자막을 잘라 냄
R50 = dict(
    slug="맞으면-처음부터인-게임",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(640.0, 11),  # 게임 배경음과 효과음 구간(자막 없음), 원본 평균 -30.4dB, 최대 -15.9dB
    # 본사 유튜브 bjGSde0Qki0(2024-07-02, 프로젝트반 팀 작품). 규칙 설명은 화면 자막에서 읽음.
    # 본사 릴스 2024-06-19~11월 설명 30건을 읽어 같은 영상이 없음을 확인(2026-12-28). 게임 제목 화면은 쓰지 않음.
    cuts=[(525.0, 527.2, _R50), (570.2, 572.5, _R50), (211.2, 213.7, _R50), (218.3, 220.8, _R50), (240.0, 242.7, _R50), (607.0, 609.8, _R50), (372.0, 374.5, _R50), (466.0, 468.5, _R50), (686.5, 688.8, _R50), (701.0, 704.2, _R50B), (651.0, 660.6, _R50)],
    scenes=[
        ("s1", scene("수강생 팀이 만든 게임", '번개 한 번 맞으면<br><span class="o">처음부터</span>예요', "보스가 번개를 다섯 번 내리쳐요", "o", "본사 프로젝트반 수강생들이<br>3개월 동안 만들었어요."), 0.0, 4.5),
        ("s2", scene("그래서 넣은 규칙 하나", '전사와 도적을<br><span class="g">바꿔 가며</span> 싸워요', "01 버튼 하나로 교대", "g", "게이지가 다 차야<br>다시 바꿀 수 있어요."), 4.5, 9.5),
        ("s3", scene("살아남는 방법", '스킬을 쓰는 동안은<br><span class="b">맞지 않아요</span>', "02 바꾸는 순간도 무적", "b", "번개가 떨어질 때<br>언제 누를지가 중요해져요."), 9.5, 15.0),
        ("s4", scene("보스를 만나려면", '<span class="g">아홉 마리</span>를<br>모두 잡아야 해요', "03 남기면 못 들어가요", "g", "몇 마리를 잡았는지<br>화면 위에 보여 줘요."), 15.0, 20.0),
        ("s5", scene("다시 하게 만드는 것", '빨리 깨면<br><span class="o">등급</span>이 올라가요', "04 S부터 D까지 다섯 단계", "o", "75초 안에 깨면 S예요.<br>이번 판은 B가 나왔어요."), 20.0, 25.5),
        ("s6", scene("여기부터는 저희 이야기", '게임을 만들고 싶다면<br><span class="g">규칙 하나</span>부터 적어요', "좋아하는 게임에서 골라 보기", "line", "왜 그렇게 만들었는지 적어 보면<br>내 게임에 넣을 규칙이 보여요."), 25.5, 31.0),
    ],
    end=("end", endcard("$ ./rule --add 1", '어떤 규칙을 넣을지<br><span class="g">상담</span>에서 얘기해요', "좋아하는 게임 이야기부터 해도 돼요.<br>기획과 프로그래밍 중 맞는 쪽을 찾아요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 31.0, 35.0),
)

_R51 = "crop=iw*0.8:ih*0.8:iw*0.1:0"  # 아래 자막과 오른쪽 아래 아이콘을 잘라 냄
R51 = dict(
    slug="네-명이-만든-괴물-게임",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(8.0, 1),  # 예고편 음악 구간
    # 본사 유튜브 P5Wk7P3jRsk(2025-08-12, 팀 프로젝트). 규칙은 게임 안 설명서(가스·셔터·스프링클러)와 괴물 정보지에서 읽음.
    # 인원·역할·기간은 영상 설명란. 본사 릴스 2025-07~2026-12 설명 221건에 같은 게임 없음(2026-12-29). 죄수 설정·게임 오버 화면·게임 제목은 쓰지 않음.
    cuts=[(4.0, 5.9, _R51), (8.0, 9.3, _R51), (12.2, 13.5, _R51),
          (224.5, 227.0, "crop=iw*0.42:ih*0.5:iw*0.29:ih*0.12"), (211.0, 213.5, "crop=iw*0.34:ih*0.42:iw*0.49:ih*0.16"),
          (290.2, 292.7, _R51), (236.0, 238.5, _R51), (263.0, 268.5, _R51), (297.0, 302.5, _R51),
          (144.0, 146.7, _R51), (166.0, 168.8, _R51), (293.0, 297.0, _R51)],
    scenes=[
        ("s1", scene("수강생 팀이 만든 게임", '이 괴물,<br><span class="o">네 명</span>이 만들었어요', "3개월 동안 만든 공포 게임", "o", "수강생 네 명이 한 팀으로<br>역할을 나눠 맡았어요."), 0.0, 4.5),
        ("s2", scene("괴물에게는 약점이 있어요", '<span class="g">설명서</span>부터<br>읽어야 해요', "01 이 괴물의 약점은 빛", "g", "빛을 받으면 예민해진다고<br>정보지에 적혀 있어요."), 4.5, 9.5),
        ("s3", scene("괴물을 가리는 방법", '레버를 내리면<br><span class="b">셔터</span>가 닫혀요', "02 가리느냐, 지켜보느냐", "b", "셔터를 닫느냐에 따라<br>괴물의 흥분도가 달라져요."), 9.5, 14.5),
        ("s4", scene("폭주를 막으려면", '가스 다섯 개의<br><span class="g">순서</span>를 맞혀요', "03 틀리면 더 불안정해져요", "g", "몇 개가 맞았는지 알려 줘서<br>다음 답을 좁혀 갈 수 있어요."), 14.5, 20.0),
        ("s5", scene("시간이 모자랄 때", '물을 뿌리면<br><span class="o">10초</span> 멈춰요', "04 쓰고 나면 다시 충전", "o", "밸브를 길게 눌러야 채워져서<br>언제 쓸지가 고민이에요."), 20.0, 25.5),
        ("s6", scene("넷이 나눠 맡은 일", '기획, 2D, 3D,<br><span class="g">프로그래밍</span>', "그림만, 코드만 맡아도 팀이 돼요", "line", "혼자 다 할 줄 몰라도<br>게임 하나를 만들 수 있어요."), 25.5, 31.0),
    ],
    end=("end", endcard("$ ./team --join", '넷 중 어떤 일이<br><span class="g">나한테</span> 맞을까요?', "좋아하는 게임 이야기부터 해도 돼요.<br>맞는 역할을 상담에서 같이 찾아요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 31.0, 35.0),
)

_R52G = "crop=iw:ih*0.86:0:ih*0.07"  # 위아래 검은 띠와 로고 자리를 잘라 냄
_R52Z = "crop=iw*0.5625:ih*0.57:iw*0.094:ih*0.153"  # 말과 표정만 크게
_R52H = "crop=iw*0.8:ih*0.76:iw*0.1:ih*0.16"  # 위쪽 표시줄까지 잘라 냄
_R52S = "crop=iw*0.86:ih*0.57:iw*0.07:ih*0.215"  # 스케치 장면
R52 = dict(
    slug="화난-말을-달래는-목장-게임",
    foot="상담 042-716-7439 · 프로필 링크에서 신청",
    audio=(5.0, 17),  # 원본 배경 음악이 작아 키움
    # 본사 유튜브 Z8sSwnT69a4(2024-01-15, 팀 프로젝트 2기). 규칙은 게임 화면의 버튼·상태창·안내 문장에서 읽음.
    # 인원·역할·기간은 영상 설명란(개발 3개월+출시 1개월). 본사 릴스 2023-08~2026-12 설명 317건에 같은 게임 없음(2026-12-30). 팀 이름·게임 제목은 쓰지 않음.
    cuts=[(177.8, 181.8, _R52Z),
          (174.6, 177.0, _R52G), (183.2, 185.8, _R52Z),
          (191.2, 194.2, _R52H), (6.0, 8.0, _R52H),
          (93.2, 95.7, _R52G), (137.3, 140.3, _R52G),
          (16.0, 18.3, _R52S), (21.9, 25.1, _R52S),
          (26.5, 29.5, _R52H), (170.2, 173.2, _R52H),
          (194.0, 196.0, _R52H), (52.1, 54.1, "crop=iw*0.5:ih*0.5:iw*0.22:ih*0.02")],
    scenes=[
        ("s1", scene("수강생 팀이 만든 게임", '말이 <span class="o">화났어요</span><br>빗질부터 해요', "표정이 바뀌는 순간을 보세요", "o", "빗으로 쓸어 주면<br>찡그린 얼굴이 풀려요."), 0.0, 4.0),
        ("s2", scene("왜 화가 났을까요?", '배고프고,<br><span class="g">지저분해서</span>예요', "01 상태창에 이유가 적혀 있어요", "g", "먹이 주기, 빗질하기, 씻기기로<br>하나씩 돌봐 줘요."), 4.0, 9.0),
        ("s3", scene("돌보기만 하는 게임은 아니에요", '마을에서는<br><span class="b">말을 타고</span> 다녀요', "02 말과 함께 움직이는 재미", "b", "목장에서 돌본 말이<br>마을에서는 발이 돼 줘요."), 9.0, 14.0),
        ("s4", scene("목장 살림도 해야죠", '씨앗을 사서<br>심고 <span class="g">팔아요</span>', "03 자라는 데 시간이 걸려요", "g", "비싼 씨앗일수록 오래 걸려서<br>무엇을 심을지 고민하게 돼요."), 14.0, 19.5),
        ("s5", scene("이야기는 스케치로", '회사원이 짐을 싸서<br><span class="o">목장</span>으로 와요', "04 설명 대신 그림 몇 장", "o", "긴 글 없이 흑백 그림만 넘겨도<br>주인공의 사정이 보여요."), 19.5, 25.0),
        ("s6", scene("다섯 명이 나눠 맡았어요", '기획, 원화, 캐릭터,<br>배경, <span class="g">프로그래밍</span>', "개발 3개월, 출시 준비 1개월", "line", "한 사람이 다 하지 않아도<br>게임 하나가 나와요."), 25.0, 31.0),
    ],
    end=("end", endcard("$ ./ranch --start", '어떤 게임을<br><span class="g">만들고</span> 싶어요?', "떠오르는 장면 하나면 충분해요.<br>무엇부터 배울지 상담에서 같이 정해요.", "프로필 링크에서 상담 신청", "042-716-7439", "SBS아카데미게임학원 대전점 · 둔산동"), 31.0, 35.0),
)

REELS = {"38": R38, "39": R39, "40": R40, "41": R41, "42": R42, "43": R43, "44": R44, "45": R45, "46": R46, "47": R47, "48": R48, "49": R49, "50": R50, "51": R51, "52": R52}

RENDER_JS = r"""
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
(async () => {
  const b = await chromium.launch(process.env.PLAYWRIGHT_CHANNEL ? { channel: process.env.PLAYWRIGHT_CHANNEL } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const f of process.argv.slice(2)) {
    await p.goto(pathToFileURL(f).href);
    await p.evaluate(() => document.fonts.ready);
    await (await p.$(".canvas")).screenshot({ path: f.replace(/\.html$/, ".png"), omitBackground: true });
  }
  await b.close();
})();
"""


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main():
    key, source = sys.argv[1], str(Path(sys.argv[2]))
    spec = REELS[key]
    layers = [("chrome", html(chrome(spec["foot"])), None, None)] + list(spec["scenes"]) + [spec["end"]]
    pngs = []
    for name, body, _, _ in layers:
        f = SRC / f"r{key}_{name}.html"
        f.write_text(body if name == "chrome" else html(body), encoding="utf-8")
        pngs.append(str(f))
    js = SRC / "_render.cjs"
    js.write_text(RENDER_JS, encoding="utf-8")
    subprocess.run(["node", str(js)] + pngs, check=True)

    total = spec["end"][3]
    x, y, w, h = BOX
    bx, by, bw, bh = BAR
    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", "-y"]
    for a, b, *_ in spec["cuts"]:  # (시작, 끝) 또는 (시작, 끝, 그 구간에만 거는 필터)
        cmd += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", source]
    n = len(spec["cuts"])
    a0, gain = spec["audio"]
    cmd += ["-ss", str(a0), "-t", str(total), "-i", source]          # n: 소리
    for p in pngs:
        cmd += ["-loop", "1", "-framerate", "30", "-t", str(total), "-i", p.replace(".html", ".png")]  # n+1: 틀, n+2…: 장면
    vf = ("," + spec["vf"]) if spec.get("vf") else ""
    pre = [(c[2] + ",") if len(c) > 2 else "" for c in spec["cuts"]]
    fc = [f"[{k}:v]fps=30,{pre[k]}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1{vf},setpts=PTS-STARTPTS[c{k}]" for k in range(n)]
    fc.append("".join(f"[c{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[vid]")
    fc.append(f"color=c={TRACK}:s=1080x1920:r=30:d={total}[canvas]")
    fc.append(f"color=c=0x{GREEN[1:]}:s={bw}x{bh}:r=30:d={total}[barsrc]")
    fc.append(f"[canvas][vid]overlay={x}:{y}:eof_action=repeat[l0]")
    fc.append(f"[l0][barsrc]overlay=x='{bx}-{bw}+{bw}*t/{total}':y={by}[l1]")
    fc.append(f"[l1][{n + 1}:v]overlay=0:0[l2]")
    last = "l2"
    for i, (_, _, a, b) in enumerate(list(spec["scenes"]) + [spec["end"]]):
        idx = n + 2 + i
        is_end = i == len(spec["scenes"])
        fade = f"fade=t=in:st={a}:d={0.35 if is_end else 0.25}:alpha=1" + ("" if is_end else f",fade=t=out:st={b - 0.15}:d=0.15:alpha=1")
        if i == 0:  # 첫 장면은 처음부터 또렷하게(표지로 쓰이는 첫 화면이 흐리지 않게)
            fade = f"fade=t=out:st={b - 0.15}:d=0.15:alpha=1"
        fc.append(f"[{idx}:v]format=rgba,{fade}[t{i}]")
        fc.append(f"[{last}][t{i}]overlay=0:0:enable='between(t,{a},{b})'[m{i}]")
        last = f"m{i}"
    fc.append(f"[{n}:a]asetpts=PTS-STARTPTS,volume={gain}dB,afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.6}:d=1.6,apad=whole_dur={total}[a]")
    out = HERE / "reels" / f"r{key}_{spec['slug']}.mp4"
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[a]", "-t", str(total),
            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print("saved", out.relative_to(HERE.parent), f"{total:.1f}s")


if __name__ == "__main__":
    main()
