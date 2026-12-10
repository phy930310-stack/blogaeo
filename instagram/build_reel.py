"""편집 릴스 만들기 (2026-11-30, brand/channels.md '인스타 성장 점검').

    python -X utf8 instagram/build_reel.py 28 <원본 영상 경로>

본사 영상을 그대로 올리지 않고, 그 위에 우리 것을 얹는다.
  1) 상단 띠: 독자 상황을 묻는 우리 질문(영상 내내) — 원본 제목 자리를 덮는다
  2) 정보 판: 원본에 없던 정보(우리 카드뉴스·블로그 내용)를 뒤쪽 구간에 단계별로
  3) 끝 화면: 저장 권유 → 상담 안내(소리는 서서히 줄임)
영상·소리는 원본 구간을 끊지 않고 쓴다(말 중간을 자르지 않으려고). 글자만 있는 화면·무음은 만들지 않는다.

산출: instagram/reels/rNN_<slug>.mp4 (1080×1920, H.264 30fps + AAC), 겹침 원본 HTML은 instagram/reels/src/.
겹침 PNG는 Playwright로 투명 배경 렌더링(NODE_PATH에 playwright, PLAYWRIGHT_CHANNEL=chrome).
"""
import os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "reels" / "src"
SRC.mkdir(parents=True, exist_ok=True)
FONT = "../../../.claude/skills/aeo-blog/assets/fonts"
LOGO = "../../assets/src/logo/SBS아카데미게임학원_White.png"
NAVY, ORANGE, W70 = "#1E2A78", "#FF5A36", "rgba(255,255,255,.72)"

CSS = f"""
@font-face{{font-family:P;src:url({FONT}/Pretendard-Regular.otf);font-weight:400}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-SemiBold.otf);font-weight:600}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-Bold.otf);font-weight:700}}
@font-face{{font-family:P;src:url({FONT}/Pretendard-ExtraBold.otf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:transparent}}
.canvas{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:P;word-break:keep-all;color:#fff}}
.band{{position:absolute;left:0;right:0;top:0;height:590px;background:{NAVY};padding:232px 72px 0}}
.band .who{{font-size:38px;font-weight:600;color:{W70};letter-spacing:-.6px}}
.band h1{{margin-top:18px;font-size:104px;line-height:1.1;font-weight:800;letter-spacing:-4px}}
.band .src{{position:absolute;left:72px;bottom:30px;font-size:27px;font-weight:500;color:{W70}}}
.mark{{color:{ORANGE}}}
.panel{{position:absolute;left:0;right:0;top:590px;height:470px;background:{NAVY};padding:44px 72px 0;border-top:6px solid {ORANGE}}}
.panel .k{{font-size:36px;font-weight:600;color:{W70};letter-spacing:-.6px}}
.panel h2{{margin-top:10px;font-size:66px;line-height:1.15;font-weight:800;letter-spacing:-2.4px}}
.steps{{margin-top:30px;display:flex;align-items:center;gap:18px;font-size:50px;font-weight:800;letter-spacing:-1.5px}}
.steps i{{font-style:normal;font-size:40px;font-weight:600;color:{W70}}}
.steps b{{padding:10px 26px;border:3px solid #fff;border-radius:6px;font-weight:800}}
.steps b.hot{{background:{ORANGE};border-color:{ORANGE}}}
.panel .note{{margin-top:24px;font-size:44px;line-height:1.35;font-weight:700;letter-spacing:-1px}}
.panel .tiny{{position:absolute;left:72px;bottom:20px;font-size:28px;font-weight:500;color:{W70}}}
.end{{position:absolute;inset:0;background:{NAVY};padding:440px 84px 0}}
.end h1{{font-size:112px;line-height:1.12;font-weight:800;letter-spacing:-4px}}
.end p{{margin-top:44px;font-size:46px;line-height:1.45;font-weight:600;letter-spacing:-1px}}
.end .go{{margin-top:70px;font-size:50px;font-weight:800;letter-spacing:-1.2px;padding-top:40px;border-top:3px solid rgba(255,255,255,.3)}}
.end .nap{{margin-top:22px;font-size:36px;line-height:1.5;font-weight:500;color:{W70}}}
.end img{{position:absolute;left:84px;bottom:420px;height:46px}}
"""


def html(body, extra=""):
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="canvas">{body}</div></body></html>'


def band(who, title, src):
    return f'<div class="band"><p class="who">{who}</p><h1>{title}</h1><p class="src">{src}</p></div>'


def panel(k, h2, steps="", note="", tiny=""):
    s = f'<div class="steps">{steps}</div>' if steps else ""
    n = f'<p class="note">{note}</p>' if note else ""
    t = f'<p class="tiny">{tiny}</p>' if tiny else ""
    return f'<div class="panel"><p class="k">{k}</p><h2>{h2}</h2>{s}{n}{t}</div>'


def end(h1, p, go, nap):
    return f'<div class="end"><h1>{h1}</h1><p>{p}</p><p class="go">{go}</p><p class="nap">{nap}</p><img src="{LOGO}" alt=""></div>'


# ---------- r28 포트폴리오, 완성작만 넣었나요? (2026-11-30) ----------
# 원본: 본사 유튜브 쇼츠 8H1k7ZZrnts 「100% 광탈하는 포트폴리오의 치명적 공통점」(2026년 6월 웹툰 세미나, 56.9초, 1280×2276).
#   본사 인스타 릴스 탭(2026-11-30 비로그인으로 보이는 44편)에는 없는 영상.
# 쓰는 구간: 0~47.6초(끊지 않음). 자막 요지 — 스튜디오에 포트폴리오를 내고 떨어지는 이유 1위는 비슷한 내용(작품 분석·시장 분석)만 채운 것,
#   참여한 작품의 콘티·중간 단계·완성 원고를 한 페이지에 보여 주라는 이야기.
# 더한 정보(원본에 없음): 그림 포트폴리오에서의 적용 — 러프·선화·채색을 단계마다 저장(카드 25 '과정 남기기', 작성자 조언임을 화면에 밝힘).
R28_BAND = band("포트폴리오를 만들고 있다면", '완성작만<br>넣었나요<span class="mark">?</span>', "화면은 본사 2026년 6월 웹툰 세미나 · 웹툰 스튜디오 지원 포트폴리오 이야기")
R28_TINY = "그림 쪽 적용은 세미나 내용이 아니라 저희가 권하는 방법이에요."
R28_STEPS = '<b>러프</b><i>다음</i><b>선화</b><i>다음</i><b class="hot">채색</b>'
R28 = dict(
    slug="포트폴리오-완성작만",
    t0=0.0, t1=47.6, end=2.6,
    overlays=[  # (이름, 본문, 시작, 끝) — 시간은 잘라 낸 구간 기준(초)
        ("band", R28_BAND, 0.0, 47.6),
        ("p1", R28_BAND + panel("그림 포트폴리오라면", "과정도 같이 내요."), 33.0, 36.5),
        ("p2", R28_BAND + panel("그림 포트폴리오라면", "과정도 같이 내요.", R28_STEPS), 36.5, 41.0),
        ("p3", R28_BAND + panel("그림 포트폴리오라면", "과정도 같이 내요.", R28_STEPS, "단계마다 따로 저장해 두세요.", R28_TINY), 41.0, 47.6),
        ("end", end("저장해 두고<br>포트폴리오<br>정리할 때<br>꺼내 보세요.", "그려 둔 그림, 그대로 가져오세요.<br>지금 어디쯤인지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 47.6, 50.2),
    ],
)

# ---------- r29 3D 포트폴리오, 렌더 한 장만 넣었나요? (2026-12-01) ----------
# 원본: 본사 유튜브 쇼츠 NgKVF2R07CY 「게임 그래픽 포트폴리오, 다양하게 구성하는 방법이 궁금해?」(59.9초, 1080×1920, 말 자막 없음).
#   화면: 원화(0~3초) → 3D 모델(4~9초) → 게임 로비·게임 안 화면(10초~). 본사 인스타 릴스 탭(2026-11-30에 본 44편)에는 없음.
#   원본 제목 줄에 강사 이름이 있어 상단 띠로 덮는다(영상 속 인물 이름은 쓰지 않음). 본사 채널 영상임을 화면에 밝힌다.
# 쓰는 구간: 0~30초. 더한 정보: ① 지금 화면이 어느 단계인지(원화·3D 모델·게임 화면) ② 포트폴리오에 같이 넣을 세 가지
#   (격자선·텍스처 맵·엔진 화면 — posts/2026-12-01_게임-3D-모델러-포트폴리오, 같은 날 카드 30과 같은 내용, 작성자 권고임을 화면에 밝힘).
R29_CSS = f"""
.band{{height:500px;padding:188px 64px 0}}
.band .who{{font-size:37px}}
.band h1{{margin-top:12px;font-size:100px;line-height:1.08}}
.panel{{top:1392px;height:336px;padding:26px 64px 0;border-top:6px solid {ORANGE}}}
.panel .k{{font-size:34px}}
.steps{{margin-top:16px;gap:14px;font-size:46px}}
.steps b{{padding:8px 22px}}
.steps i{{font-size:34px}}
.steps b.dim{{border-color:rgba(255,255,255,.35);color:rgba(255,255,255,.45)}}
.panel .tiny{{bottom:16px;left:64px;font-size:25px}}
"""
R29_BAND = '<div class="band"><p class="who">3D 모델링을 혼자 익히고 있다면</p><h1>렌더 한 장만<br>넣었나요<span class="mark">?</span></h1></div>'
R29_SRC = "화면은 본사 채널의 게임 그래픽 포트폴리오 영상이에요."


def r29_stage(hot):
    names = ["원화", "3D 모델", "게임 화면"]
    chips = "<i>다음</i>".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return R29_BAND + f'<div class="panel"><p class="k">지금 화면은</p><div class="steps">{chips}</div><p class="tiny">{R29_SRC}</p></div>'


def r29_add(n):
    names = ["격자선", "텍스처 맵", "엔진 화면"]
    chips = "".join(f'<b class="{"hot" if i < n else "dim"}">{x}</b>' for i, x in enumerate(names))
    return R29_BAND + f'<div class="panel"><p class="k">포트폴리오에는 이것도 같이 넣어요</p><div class="steps">{chips}</div><p class="tiny">공고 세 건을 읽고 저희가 권하는 구성이에요. {R29_SRC}</p></div>'


R29 = dict(
    slug="3D-포트폴리오-렌더만", css=R29_CSS,
    t0=0.0, t1=30.0, end=2.6,
    overlays=[
        ("s1", r29_stage(0), 0.0, 4.0),
        ("s2", r29_stage(1), 4.0, 10.0),
        ("s3", r29_stage(2), 10.0, 16.0),
        ("a1", r29_add(1), 16.0, 20.0),
        ("a2", r29_add(2), 20.0, 24.0),
        ("a3", r29_add(3), 24.0, 30.0),
        ("end", end("저장해 두고<br>포트폴리오<br>묶을 때<br>꺼내 보세요.", "만들던 모델, 그대로 가져오세요.<br>뭐가 비었는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 30.0, 32.6),
    ],
)

# ---------- r30 웹툰 작가, 끝까지 그려 봤나요? (2026-12-02) ----------
# 원본: 본사 유튜브 쇼츠 vb9Vyjf4_ig 「웹툰 작가 되고 싶은 사람? 이거 꼭 보세요」(2024-12-09, 57.1초, 1080×1920) — 청강대 웹툰학과 합격생 인터뷰 미리보기.
#   본사 인스타 대조(2026-12-02, 로그인한 크롬으로 릴스 탭 280편·2023-09까지): 2024-12~2025-06에는 본사 릴스가 한 편도 없어 겹치지 않음.
#   먼저 고른 sTzdWwLf8B8(플랫폼 결)은 본사 인스타 2026-06-02 릴스와 같은 영상이라 버림.
# 쓰는 구간: 15.35~52.3초(장면 전환 15.349·52.386 사이, 두 질문의 답을 끊지 않고 씀).
#   자막 요지 — ① 포트폴리오 준비에서 힘들었던 점: 혼자 스토리를 짜고 연출하는 게 처음이라 어려웠고, 혼자서 끝까지 해낸 경험이 기억에 남는다
#   ② 받은 도움: 어떤 장르를 해야 독자가 좋아할지 고민을 상담하듯 이야기했다.
# 화면 배치: 원본 제목 띠(0~320px)는 우리 상단 띠로, 아래 '풀버전 보러가기' 띠(1600px~)는 빈 네이비로 덮는다(우리 계정에는 풀버전이 없음).
#   정보 판은 얼굴과 말 자막 사이(1150~1486px). 인물 이름은 원본에도 없고 우리도 쓰지 않는다. 본사 채널 영상임을 화면과 캡션에 밝힌다.
# 더한 정보(원본에 없음): ① 지금 말하는 대목이 어디인지(스토리·연출·끝까지) ② 웹툰 작가가 되는 세 갈래와 갈래마다 내는 것
#   (posts/2026-12-02_웹툰-작가-되는-법, 같은 날 카드 31과 같은 내용, 저희가 정리한 것임을 화면에 밝힘).
R30_CSS = f"""
.band{{height:330px;padding:112px 64px 0}}
.band .who{{font-size:36px}}
.band h1{{margin-top:8px;font-size:98px;line-height:1.08;white-space:nowrap}}
.panel{{top:1150px;height:336px;padding:26px 64px 0;border-top:6px solid {ORANGE}}}
.panel .k{{font-size:34px}}
.steps{{margin-top:16px;gap:14px;font-size:46px}}
.steps b{{padding:8px 22px}}
.steps b.dim{{border-color:rgba(255,255,255,.35);color:rgba(255,255,255,.45)}}
.panel .note{{margin-top:14px;font-size:38px;line-height:1.3;font-weight:700}}
.panel .tiny{{bottom:16px;left:64px;font-size:25px}}
.foot{{position:absolute;left:0;right:0;top:1600px;height:320px;background:{NAVY}}}
"""
R30_BAND = '<div class="band"><p class="who">웹툰 작가가 되고 싶다면</p><h1>끝까지 그려 봤나요<span class="mark">?</span></h1></div><div class="foot"></div>'
R30_SRC = "화면은 본사 채널의 청강대 웹툰학과 합격생 인터뷰예요."


def r30_stuck(hot):
    names = ["스토리", "연출", "끝까지 완성"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return R30_BAND + f'<div class="panel"><p class="k">혼자 준비할 때 막히는 곳</p><div class="steps">{chips}</div><p class="tiny">{R30_SRC}</p></div>'


def r30_route(n, note=""):
    names = ['직접 올리기', '공모·투고', '제작사 취업']
    chips = "".join(f'<b class="{"hot" if i < n else "dim"}">{x}</b>' for i, x in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return R30_BAND + f'<div class="panel"><p class="k">웹툰 작가가 되는 길은 세 갈래예요</p><div class="steps">{chips}</div>{extra}<p class="tiny">세 갈래는 저희 정리예요. 화면은 본사 채널의 합격생 인터뷰예요.</p></div>'


R30 = dict(
    slug="웹툰-작가-끝까지", css=R30_CSS,
    t0=15.35, t1=52.3, end=2.6,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r30_stuck(0), 0.0, 2.0),
        ("s2", r30_stuck(1), 2.0, 9.6),
        ("s3", r30_stuck(2), 9.6, 13.5),
        ("a1", r30_route(1), 13.5, 18.0),
        ("a2", r30_route(2), 18.0, 22.5),
        ("a3", r30_route(3), 22.5, 27.0),
        ("a4", r30_route(3, "공모와 투고는 완성한 1화부터 받아요."), 27.0, 36.95),
        ("end", end("저장해 두고<br>원고 시작할 때<br>꺼내 보세요.", "그리던 원고, 그대로 가져오세요.<br>어디서 막혔는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 36.95, 39.55),
    ],
)

# ---------- r31 '뒤에 재밌어요', 지금도 통할까요? (2026-12-03) ----------
# 원본: 본사 유튜브 쇼츠 b0N6oXOLw_Q 「독자에 맞춰 글을 써야 하는 이유」(2025-12-02, 87초, 1080×1920) — 본사 웹소설 토크쇼 강연의 한 대목, 말 자막 있음.
#   본사 인스타 대조(2026-12-03, 로그인한 크롬으로 릴스 탭 370편): 2025-12-02에 올린 릴스가 없고,
#   앞뒤 릴스(2025-11-13·11-14 두 편·12-19·12-26)를 열어 보니 지스타·게임 소식·웹툰 퀴즈라 겹치지 않음.
#   웹툰 PD를 다룬 쇼츠 7편은 모두 유튜브 게시일과 같은 날 본사 릴스가 있어 쓰지 않음.
# 쓰는 구간: 49.03~86.9초(쉬는 구간 48.11~49.03 뒤부터 말이 끝나는 86.4초까지, 끊지 않음).
#   자막 요지 — 예전에는 독자에게 '좀 더 참아, 뒤에 재밌어'라고 할 수 있었다 → 지금은 '다음 화부터 재밌습니다'가 안 통한다
#   → 붙잡아야 하는 독자는 지금의 독자고, 지금은 훨씬 직관적인 걸 본다.
# 화면 배치: 원본 제목 띠(0~655px, 강연자 이름이 들어 있음)는 우리 상단 띠와 정보 판으로, 아래 손글씨 소개(1470px~, 강연자 이름)는 빈 네이비로 덮는다.
#   영상(655~1262px)과 말 자막(~1400px)은 그대로 둔다. 인물 이름은 쓰지 않고, 본사 채널 영상임을 화면과 캡션에 밝힌다.
# 더한 정보(원본에 없음): ① 지금 말하는 대목(예전 독자·지금 독자) ② 작품 기획을 맡는 직업 웹툰 PD의 일 세 가지와 공고가 작화 실력을 묻지 않았다는 점
#   (posts/2026-12-03_웹툰-PD-되는-법, 같은 날 카드 32와 같은 내용, 저희가 붙인 이야기임을 화면에 밝힘).
R31_CSS = f"""
.band{{height:392px;padding:112px 64px 0}}
.band .who{{font-size:36px}}
.band h1{{margin-top:8px;font-size:90px;line-height:1.1;white-space:nowrap;letter-spacing:-3.5px}}
.panel{{top:386px;height:270px;padding:20px 64px 0;border-top:6px solid {ORANGE}}}
.panel .k{{font-size:34px}}
.steps{{margin-top:14px;gap:14px;font-size:44px}}
.steps b{{padding:8px 22px}}
.steps b.dim{{border-color:rgba(255,255,255,.35);color:rgba(255,255,255,.45)}}
.panel .note{{margin-top:14px;font-size:36px;line-height:1.3;font-weight:700}}
.foot{{position:absolute;left:0;right:0;top:1420px;height:500px;background:{NAVY};padding:22px 64px 0;font-size:26px;font-weight:500;color:{W70}}}
"""
R31_BAND = '<div class="band"><p class="who">웹툰·웹소설 일을 하고 싶다면</p><h1>‘뒤에 재밌어요’<br>지금도 통할까요<span class="mark">?</span></h1></div>'


def r31_foot(text):
    return f'<div class="foot">{text}</div>'


def r31_reader(hot, note):
    names = ["예전 독자", "지금 독자"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return (R31_BAND + f'<div class="panel"><p class="k">강연에서 지금 말하는 독자</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("화면은 본사 채널의 웹소설 토크쇼 강연이에요."))


def r31_pd(n, note=""):
    names = ["기획", "작가 소통", "원고 검수"]
    chips = "".join(f'<b class="{"hot" if i < n else "dim"}">{x}</b>' for i, x in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return (R31_BAND + f'<div class="panel"><p class="k">작품 기획을 맡는 직업, 웹툰 PD</p><div class="steps">{chips}</div>{extra}</div>'
            + r31_foot("PD 이야기는 강연 내용이 아니라 저희가 붙였어요. 화면은 본사 채널 강연이에요."))


R31 = dict(
    slug="뒤에-재밌어요-웹툰PD", css=R31_CSS,
    t0=49.03, t1=86.9, end=2.6,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r31_reader(0, "‘좀 참아, 뒤에 재밌어’가 통했대요."), 0.0, 9.9),
        ("s2", r31_reader(1, "‘다음 화부터 재밌어요’가 안 통한대요."), 9.9, 20.4),
        ("a1", r31_pd(1), 20.4, 24.0),
        ("a2", r31_pd(2), 24.0, 27.5),
        ("a3", r31_pd(3), 27.5, 31.0),
        ("a4", r31_pd(3, "공고 네 건 중 작화 실력을 물은 곳은 없었어요."), 31.0, 37.87),
        ("end", end("저장해 두고<br>기획안 쓸 때<br>꺼내 보세요.", "읽은 작품 목록, 그대로 가져오세요.<br>어디부터 채울지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 37.87, 40.47),
    ],
)

# ── r32 「글이 안 써질 때, 100점을 쓰려 하나요?」 — 원본 GAm4DExxbLA(본사 웹소설 토크쇼 강연, 화면 배치가 r31과 같음)
R32_BAND = '<div class="band"><p class="who">웹소설을 쓰고 싶다면</p><h1>글이 안 써질 때<br>100점을 쓰려 하나요<span class="mark">?</span></h1></div>'


def r32_talk(hot, note):
    names = ["100점 쓰기", "80점 쓰기"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return (R32_BAND + f'<div class="panel"><p class="k">강연에서 지금 하는 말</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("화면은 본사 채널의 웹소설 토크쇼 강연이에요."))


def r32_route(n, note=""):
    names = ["무료 연재", "투고", "공모전"]
    chips = "".join(f'<b class="{"hot" if i < n else "dim"}">{x}</b>' for i, x in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return (R32_BAND + f'<div class="panel"><p class="k">그 80점, 내놓는 길은 세 가지</p><div class="steps">{chips}</div>{extra}</div>'
            + r31_foot("데뷔 경로는 강연 내용이 아니라 저희가 붙였어요.<br>수치는 2024년 웹소설 산업 현황 실태조사(창작자 800명 응답)."))


R32 = dict(
    slug="글이-안-써질-때-웹소설", css=R31_CSS,
    t0=0.0, t1=42.3, end=2.6, mute_tail=True,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r32_talk(-1, "잘될 기대 없이, 배우려고 썼대요."), 0.0, 14.9),
        ("s2", r32_talk(0, "역량이 100일 때 100점은 어렵대요."), 14.9, 27.3),
        ("s3", r32_talk(1, "80을 쓰다 보면 역량이 는대요."), 27.3, 32.4),
        ("a1", r32_route(1), 32.4, 34.8),
        ("a2", r32_route(2), 34.8, 37.0),
        ("a3", r32_route(3, "작가 800명 중 54.9%가 무료 연재로 데뷔했어요."), 37.0, 42.3),
        ("end", end("저장해 두고<br>글이 막힐 때<br>꺼내 보세요.", "쓰다 만 원고, 그대로 가져오세요.<br>어디서 멈췄는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 42.3, 44.9),
    ],
)

# ── r33 「웹툰 계약, 만난 날 도장 찍나요?」 (2026-12-05) — 원본 nfp3PNv3V38(본사 유튜브 쇼츠 「웹툰 작가 계약 전 체크리스트 3가지」, 2026-10-13, 98초, 720×1280)
#   본사 인스타 릴스 374편(2026-12-05 수집)과 대조: 2026-10-01~10-22 릴스 캡션에 같은 영상이 없음(_workspace/hq_lists/free.py 결과 FREE).
# 쓰는 구간: 48.35~90.9초(끊지 않음, '근데 그 대면 미팅에서…'부터). 앞 0~20초는 작가 배분 비율 이야기라 쓰지 않는다(수익 수치로 끌지 않는다는 규칙).
#   자막 요지 — 대면 미팅 자리에서 계약서를 쓰는 건 아니다 → 가계약서를 받아 충분히 검토한 뒤 계약한다, 만난 자리에서 계약하는 경우는 거의 없다
#   → 협업은 양쪽 다 완벽할 수 없다는 걸 인정하고, 서로의 파트가 아니어도 보완할 방법을 고민하면 좋다.
# 화면 배치: 원본 제목(0~500px, 비율 이야기 제목)은 우리 상단 띠와 정보 판으로 덮는다. 그림(501~1587px)과 말 자막, 아래 본사 로고는 그대로 둔다.
#   화면에 강연자가 나오지 않고 이름도 쓰지 않는다. 본사 채널 영상임을 화면과 캡션에 밝힌다.
# 더한 정보(원본에 없음): ① 지금 말하는 대목(미팅·가계약서·검토·계약) ② 파트를 나눠 맡는 일인 웹툰 어시스턴트의 공정 네 가지와
#   공고 다섯 건 중 네 건이 신입 지원을 받았다는 점(posts/2026-12-05_웹툰-어시스턴트-되는-법, 같은 날 카드 34와 같은 내용, 저희가 붙인 이야기임을 화면에 밝힘).
R33_CSS = f"""
.band{{height:278px;padding:100px 60px 0}}
.band h1{{margin-top:0;font-size:76px;line-height:1.1;white-space:nowrap;letter-spacing:-3px}}
.panel{{top:278px;height:224px;padding:12px 60px 0;border-top:6px solid {ORANGE}}}
.panel .k{{font-size:28px}}
.steps{{margin-top:10px;gap:12px;font-size:40px;letter-spacing:-1.2px}}
.steps b{{padding:6px 20px;border-width:2px}}
.steps b.dim{{border-color:rgba(255,255,255,.35);color:rgba(255,255,255,.45)}}
.panel .note{{margin-top:10px;font-size:37px;line-height:1.3;font-weight:700;letter-spacing:-1px;white-space:nowrap}}
"""
R33_BAND = '<div class="band"><h1>웹툰 계약,<br>만난 날 도장 찍나요<span class="mark">?</span></h1></div>'


def r33_panel(k, names, hot, note, upto=False):
    lit = (lambda i: i < hot) if upto else (lambda i: i == hot)
    chips = "".join(f'<b class="{"hot" if lit(i) else "dim"}">{n}</b>' for i, n in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return R33_BAND + f'<div class="panel"><p class="k">{k}</p><div class="steps">{chips}</div>{extra}</div>'


def r33_talk(hot, note):
    return r33_panel("화면은 본사 채널 웹툰 세미나 · 지금 하는 말", ["미팅", "가계약서", "검토", "계약"], hot, note)


def r33_team(hot, note):
    return r33_panel("화면은 본사 채널 웹툰 세미나 · 지금 하는 말", ["혼자 완벽하게", "서로 보완하기"], hot, note)


def r33_assist(n, note=""):
    return r33_panel("여기부터는 저희가 붙였어요 · 공정을 나눠 맡는 어시스턴트", ["선화", "채색", "배경", "후보정"], n, note, upto=True)


R33 = dict(
    slug="웹툰-계약-만난-날-도장", css=R33_CSS,
    t0=48.35, t1=90.9, end=2.6,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r33_talk(0, "미팅 자리에서 계약서를 쓰진 않는대요."), 0.0, 4.65),
        ("s2", r33_talk(1, "가계약서를 먼저 받아 본대요."), 4.65, 12.9),
        ("s3", r33_talk(2, "충분히 검토할 시간을 갖는대요."), 12.9, 16.05),
        ("s4", r33_talk(3, "만난 자리에서 계약하는 일은 거의 없대요."), 16.05, 21.15),
        ("s5", r33_team(-1, "협업은 양쪽 다 완벽할 수 없대요."), 21.15, 28.45),
        ("s6", r33_team(-1, "그걸 서로 인정하는 게 먼저래요."), 28.45, 32.45),
        ("s7", r33_team(1, "내 파트가 아니어도 보완할 방법을 찾는대요."), 32.45, 36.15),
        ("a1", r33_assist(1), 36.15, 36.85),
        ("a2", r33_assist(2), 36.85, 37.55),
        ("a3", r33_assist(3), 37.55, 38.25),
        ("a4", r33_assist(4, "공고 다섯 건 중 네 건이 신입도 받았어요."), 38.25, 42.55),
        ("end", end("저장해 두고<br>계약 얘기 나오면<br>꺼내 보세요.", "그려 둔 그림, 그대로 가져오세요.<br>어느 공정부터 할지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 42.55, 45.15),
    ],
)

# ── r34 「강의 다음, 내 게임 하나 끝냈나요?」 (2026-12-07) — 원본 bQp1GBPTGNQ(본사 유튜브 쇼츠 「로그라이크 핵앤슬래시 액션, 1인 개발 게임 포트폴리오」, 2024-10-09, 48초, 1080×1920, 말 없이 음악 + 게임 화면 + 화면 자막)
#   본사 인스타 릴스 374편(2026-12-07 다시 수집)과 대조: 2024-09-15~11-16 릴스 캡션에 이 영상이 없음(같은 포트폴리오 연속물 중 10-02·10-16·10-30 편만 릴스에 있음).
#   먼저 고른 게임잼 예고 쇼츠 p_2ugocdbFM(2025-07-08)은 본사 릴스 2025-07-11에 같은 영상이 있어 쓰지 않음(free.py의 ±1일 기준으로는 걸러지지 않았음).
# 쓰는 구간: 2.0~44.6초(끊지 않음). 화면 자막 — 엘리트 몬스터와 조우, 연출과 대화로 스토리 진행 → 돌진·마법·기본 공격을 조합한 전투
#   → 엘리트 몬스터와 보스의 AI는 노드 기반 행동 트리로 구현 → 쿨타임·거리·공격 지속 시간에 따라 돌진·근접·원거리 공격 → 체력 절반 이하에서 2페이즈.
# 화면 배치: 원본 제목(0~528px, 게임 이름이 들어 있음)은 우리 상단 띠와 정보 판으로 덮는다. 게임 화면(528~1380px)과 화면 자막, 아래 본사 로고는 그대로 둔다.
#   만든 사람 이름·게임 이름은 쓰지 않고, 본사 채널 영상임을 화면과 캡션에 밝힌다. 대전 수강생 작품이라고 쓰지 않는다. 이 게임을 어떤 엔진으로 만들었는지는 확인하지 못해 쓰지 않는다.
# 더한 정보(원본에 없음): ① 지금 나오는 장면(스토리·전투·몬스터 AI) ② 유니티로 첫 게임을 끝내는 순서와 C# 기초 다섯 가지
#   (posts/2026-11-13_유니티-입문 네이버 판, 같은 날 카드 35와 같은 내용, 저희가 붙인 이야기임을 화면에 밝힘).
R34_CSS = R33_CSS + """
.panel{height:250px}
"""
R34_BAND = '<div class="band"><h1>강의 다음,<br>내 게임 하나 끝냈나요<span class="mark">?</span></h1></div>'


def r34_panel(k, names, hot, note, upto=False):
    lit = (lambda i: i < hot) if upto else (lambda i: i == hot)
    chips = "".join(f'<b class="{"hot" if lit(i) else "dim"}">{n}</b>' for i, n in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return R34_BAND + f'<div class="panel"><p class="k">{k}</p><div class="steps">{chips}</div>{extra}</div>'


def r34_scene(hot, note):
    return r34_panel("화면은 본사 채널의 1인 개발 포트폴리오 · 지금 나오는 장면", ["스토리", "전투", "몬스터 AI"], hot, note)


def r34_order(n, note=""):
    return r34_panel("여기부터는 저희가 붙였어요 · 유니티로 첫 게임을 끝내는 순서", ["설치", "에디터", "오브젝트", "C#", "완성"], n, note, upto=True)


R34 = dict(
    slug="강의-다음-내-게임-하나", css=R34_CSS,
    t0=2.0, t1=44.6, end=2.6,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r34_scene(0, "연출과 대화로 이야기가 시작돼요."), 0.0, 6.5),
        ("s2", r34_scene(1, "돌진·마법·기본 공격을 섞어 싸워요."), 6.5, 11.0),
        ("s3", r34_scene(2, "행동 트리로 몬스터의 판단을 만들었대요."), 11.0, 20.0),
        ("s4", r34_scene(2, "거리와 쿨타임을 보고 공격을 고른대요."), 20.0, 30.5),
        ("a1", r34_order(1), 30.5, 31.3),
        ("a2", r34_order(2), 31.3, 32.1),
        ("a3", r34_order(3), 32.1, 32.9),
        ("a4", r34_order(4), 32.9, 33.7),
        ("a5", r34_order(5, "첫 게임은 C# 기초 다섯 가지로 시작해요."), 33.7, 38.0),
        ("a6", r34_order(5, "작게 잡아서 끝까지 가는 게 먼저예요."), 38.0, 42.6),
        ("end", end("저장해 두고<br>유니티 막힐 때<br>꺼내 보세요.", "만들다 멈춘 프로젝트, 그대로 가져오세요.<br>어디서 멈췄는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 42.6, 45.2),
    ],
)

# ── r35 「재미있는 글, 그 재미가 뭘까요?」 (2026-12-08) — 원본 EoRldUvnS3w(본사 웹소설 토크쇼 강연의 '재미' 대목, 2025-10-27, 96초, 화면 배치가 r31·r32와 같음)
#   본사 인스타 대조: 2025-10~12 강연 쇼츠는 본사 릴스에 현장 스케치(2025-10-30)만 있어 겹치지 않음(2026-12-03·04 확인).
#   먼저 본 청강대 게임학과 투어 쇼츠(hMXQ1oowixI, 2026-07-07)는 본사 릴스 2026-05-29에 같은 행사 영상이 있어 뺐다.
# 쓰는 구간: 30.2~61.7초(쉬는 구간에서 끊음). 앞 0~30초는 작품 이름과 결제 금액 이야기가 섞여 쓰지 않는다.
R35_BAND = '<div class="band"><p class="who">웹소설을 쓰고 싶다면</p><h1>재미있는 글,<br>그 재미가 뭘까요<span class="mark">?</span></h1></div>'


def r35_talk(hot, note):
    names = ["재미의 뜻", "재미의 종류"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return (R35_BAND + f'<div class="panel"><p class="k">강연에서 지금 하는 말</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("화면은 본사 채널의 웹소설 토크쇼 강연이에요."))


def r35_step(n, note=""):
    names = ["장르", "시놉시스", "3만 자", "30화"]
    chips = "".join(f'<b class="{"hot" if i < n else "dim"}">{x}</b>' for i, x in enumerate(names))
    extra = f'<p class="note">{note}</p>' if note else ""
    return (R35_BAND + f'<div class="panel"><p class="k">그 재미, 글로 옮기는 네 단계</p><div class="steps">{chips}</div>{extra}</div>'
            + r31_foot("네 단계는 강연 내용이 아니라 저희가 붙였어요.<br>저희가 권하는 순서예요."))


R35 = dict(
    slug="재미가-뭘까요-웹소설", css=R31_CSS,
    t0=30.2, t1=61.7, end=2.6, mute_tail=True,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r35_talk(0, "작가들을 만날 때마다 물어봤대요."), 0.0, 8.0),
        ("s2", r35_talk(0, "보기 전과 본 뒤, 감정이 바뀌는 과정이래요."), 8.0, 15.3),
        ("s3", r35_talk(1, "웃기는 것도, 슬픈 것도 재미래요."), 15.3, 19.5),
        ("a1", r35_step(1), 19.5, 21.0),
        ("a2", r35_step(2), 21.0, 22.5),
        ("a3", r35_step(3), 22.5, 24.0),
        ("a4", r35_step(4, "앞 화는 고치지 말고 끝까지 가요."), 24.0, 31.5),
        ("end", end("저장해 두고<br>글이 막힐 때<br>꺼내 보세요.", "쓰다 만 원고, 그대로 가져오세요.<br>어디서 멈췄는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 31.5, 34.1),
    ],
)

# ── r36 「캐릭터 설정, 글로만 쓰나요?」 (2026-12-09) — 원본 uNAYtpGOK98(본사 채널 게임 개발 세미나의 'AI로 기획·디자인 협업' 대목, 2025-06-25, 38초, 화면 배치가 r31 틀과 맞음)
#   본사 인스타 대조: 2024-11-16~2025-07-10은 본사 릴스가 없고, 2025-07-11~2026-12-08 릴스 210편 캡션에 이 세미나가 없음(2026-12-09 확인).
#   2026-03-30(수강생 게임 제작)·2026-05-04(1인 개발 영상 예고)는 AI를 다루지만 다른 영상으로 판단(캡션 기준).
# 쓰는 구간: 0~38.3초 전체. 강연자가 말하는 도구 이름은 화면 글자·캡션에 옮기지 않는다.
R36_BAND = '<div class="band"><p class="who">게임 기획을 하고 싶다면</p><h1>캐릭터 설정,<br>글로만 쓰나요<span class="mark">?</span></h1></div>'


def r36_talk(hot, note):
    names = ["글 설정집", "그려서 맞추기"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return (R36_BAND + f'<div class="panel"><p class="k">강연에서 지금 하는 말</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("화면은 본사 채널의 게임 개발 세미나예요."))


def r36_add(note):
    chips = "".join(f'<b class="hot">{x}</b>' for x in ["문서", "숫자", "에디터"])
    return (R36_BAND + f'<div class="panel"><p class="k">여기부터는 저희가 붙였어요</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("공고 얘기는 강연 내용이 아니에요.<br>저희가 2026년 11월에 읽은 채용 공고 세 건 기준이에요."))


R36 = dict(
    slug="캐릭터-설정-글로만-기획", css=R31_CSS,
    t0=0.0, t1=38.3, end=2.6, mute_tail=True,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r36_talk(0, "캐릭터를 설정집 글로만 쓰고 끝낼 때가 있대요."), 0.0, 14.9),
        ("s2", r36_talk(1, "이미지 AI로 바로 그려 보며 생각을 맞췄대요."), 14.9, 24.9),
        ("s3", r36_talk(1, "설명이 막힐 때, 시안이 급할 때도 썼대요."), 24.9, 31.0),
        ("a1", r36_add("기획 공고 세 건은 문서와 숫자를 봤어요."), 31.0, 38.3),
        ("end", end("저장해 두고<br>기획서 쓸 때<br>꺼내 보세요.", "쓰던 기획서, 그대로 가져오세요.<br>어느 단계인지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 38.3, 40.9),
    ],
)

# ── r37 코딩 몰라도 게임 만드나요? (2026-12-10) ──
# 원본: 본사 채널 게임 개발 세미나 쇼츠 yY61L2PPWPo(2025-06-27, 113초, 1280×2276). r36과 같은 세미나의 다른 대목.
# 본사 인스타 대조: 2025-07-11~2026-12-08 릴스 캡션(12-09 확인)과 2026-08-20~12-09 릴스 51편 캡션(12-10 확인)에 없음.
# 쓰는 구간: 28.8~64.6초. 도구 이름을 말하는 앞부분(0~27초)은 쓰지 않고, 화면 글자·캡션에도 도구 이름을 옮기지 않는다.
R37_BAND = '<div class="band"><p class="who">게임을 만들고 싶은데</p><h1>코딩 몰라도<br>게임 만드나요<span class="mark">?</span></h1></div>'


def r37_talk(hot, note):
    names = ["괄호에서 막힘", "AI가 채워 줌"]
    chips = "".join(f'<b class="{"hot" if i == hot else "dim"}">{n}</b>' for i, n in enumerate(names))
    return (R37_BAND + f'<div class="panel"><p class="k">강연에서 지금 하는 말</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("화면은 본사 채널의 게임 개발 세미나예요."))


def r37_add(note):
    chips = "".join(f'<b class="hot">{x}</b>' for x in ["본인이 쓴 코드"])
    return (R37_BAND + f'<div class="panel"><p class="k">여기부터는 저희가 붙였어요</p><div class="steps">{chips}</div><p class="note">{note}</p></div>'
            + r31_foot("공고 얘기는 강연 내용이 아니에요.<br>저희가 2026년 11월에 읽은 채용 공고 세 건 기준이에요."))


R37 = dict(
    slug="코딩-몰라도-게임-만드나요", css=R31_CSS,
    t0=28.8, t1=64.6, end=2.6, mute_tail=True,
    overlays=[  # 시간은 잘라 낸 구간 기준(초)
        ("s1", r37_talk(0, "개발자가 아니면 괄호 닫는 데서 막힌대요."), 0.0, 8.6),
        ("s2", r37_talk(1, "AI 도구가 그 자리를 알아서 채워 준대요."), 8.6, 14.6),
        ("s3", r37_talk(1, "비개발자 출신에게 많이 권한대요."), 14.6, 22.1),
        ("s4", r37_talk(1, "세계관·작업 일지를 먼저 읽히면 잘 맞춘대요."), 22.1, 29.1),
        ("a1", r37_add("프로그래머 공고 세 건 중 두 건이 달라고 했어요."), 29.1, 35.8),
        ("end", end("저장해 두고<br>첫 게임 만들 때<br>꺼내 보세요.", "만들던 게임, 그대로 가져오세요.<br>코드를 어디까지 읽는지 같이 봐요.",
                    "프로필 링크에서 상담 신청", "SBS아카데미게임학원 대전점<br>전화 042-716-7439 · 둔산동"), 35.8, 38.4),
    ],
)

REELS = {"28": R28, "29": R29, "30": R30, "31": R31, "32": R32, "33": R33, "34": R34, "35": R35, "36": R36, "37": R37}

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
    key, source = sys.argv[1], Path(sys.argv[2])
    spec = REELS[key]
    htmls = []
    for name, body, _, _ in spec["overlays"]:
        f = SRC / f"r{key}_{name}.html"
        f.write_text(html(body, spec.get("css", "")), encoding="utf-8")
        htmls.append(str(f))
    js = SRC / "_render.cjs"
    js.write_text(RENDER_JS, encoding="utf-8")
    subprocess.run(["node", str(js)] + htmls, check=True)

    t0, t1, tail = spec["t0"], spec["t1"], spec["end"]
    total = t1 - t0 + tail
    out = HERE / "reels" / f"r{key}_{spec['slug']}.mp4"
    cmd = [ffmpeg(), "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t0), "-t", str(total), "-i", str(source)]
    for h in htmls:
        cmd += ["-i", h.replace(".html", ".png")]
    # 원본이 total보다 짧으면 마지막 화면을 늘린다(끝 화면이 덮으므로 보이지 않음)
    chain = [f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration={tail}[v0]"]
    last = "v0"
    for i, (_, _, a, b) in enumerate(spec["overlays"], 1):
        chain.append(f"[{last}][{i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[v{i}]")
        last = f"v{i}"
    fade = t1 - t0 - 0.4
    if spec.get("mute_tail"):  # 끝 화면 동안 원본의 다음 말이 새지 않게 소리를 끊는다
        chain.append(f"[0:a]atrim=0:{t1 - t0},afade=t=out:st={t1 - t0 - 0.25}:d=0.25,apad=pad_dur={tail}[a]")
    else:
        chain.append(f"[0:a]apad=pad_dur={tail},afade=t=out:st={fade}:d={tail + 0.3}[a]")
    cmd += ["-filter_complex", ";".join(chain), "-map", f"[{last}]", "-map", "[a]", "-t", str(total),
            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print("saved", out.relative_to(HERE.parent), f"{total:.1f}s")


if __name__ == "__main__":
    main()
