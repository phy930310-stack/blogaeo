# -*- coding: utf-8 -*-
"""네이버 글 폴더 → 어사이드(Aside) 세션 폴더용 임시저장 꾸러미.

어사이드 에이전트는 자기 세션 폴더 밖의 파일을 읽지 못한다. 그래서 사진·배너·지시문을
세션 폴더 안 naver/<날짜>/ 에 미리 넣어 두고, 사용자는 그 대화에 한 줄만 보낸다.

사용:
  python -X utf8 tools/naver-aside/make_package.py <글 폴더> <세션 폴더> <네이버 아이디>

- <글 폴더>: posts/YYYY-MM-DD_슬러그 (네이버_본문.txt, meta.json, images/ 필요)
- <세션 폴더>: 어사이드 대화의 세션 폴더(절대경로). 저장소에 적지 않는다.
- <네이버 아이디>: 글을 넣을 블로그 아이디. 저장소에 적지 않으려고 인자로 받는다.

본문 형식(네이버_본문.txt):
  [이미지: 파일명 / 사진 설명: …]   → photoN.png 로 복사하고 줄을 바꿔 적는다
  [글 끝 링크]                        → 상담 배너 + 글자 링크 4줄 자리(없으면 ▶ 주소 줄을 이 줄로 바꾼다)
  ※ 지도(장소)는 넣지 않는다(2026-12-21 공지: 사업부 블로그 글은 네이버 플레이스에 연동 노출됨). [지도] 줄이 있으면 중단.
발행은 하지 않는다(임시저장까지만). 주소 글자를 본문에 드러내지 않는다.
"""
import io
import json
import re
import shutil
import sys
from pathlib import Path

FORM = ("https://docs.google.com/forms/d/e/1FAIpQLSf95pz1dP6hum4XX93TrrXMCAbCY4304xuq8iRFZPAvpzJEIw/"
        "viewform?usp=pp_url&entry.607658700=%EB%84%A4%EC%9D%B4%EB%B2%84+%EB%B8%94%EB%A1%9C%EA%B7%B8")
SITES = [("게임학원 홈페이지", "https://dj-001.sbsgameacademy.com/"),
         ("웹툰학원 홈페이지", "https://dj-001.sbswebtoon.com/"),
         ("게임·웹툰 입시 안내", "https://dj-001.koreagamewebtoon.com/")]
IMG = re.compile(r"^\[이미지:\s*([^/\]]+?)\s*/\s*사진 설명:\s*(.*?)\]\s*$")


# 취재 메모 같은 말(2026-12-28 사용자 지시: 절대 넣지 않는다). 하나라도 있으면 중단한다.
BANNED = re.compile(r"영상[^.\n]{0,40}(나오지 않|없어요|알 수 없)|나오지는 않|자막(으로|을) (확인|기준)|"
                    r"작품(은|이) 아니|(확인된|확인한) (분|말|내용)(은|만)|지점 표시|어느 지점|"
                    r"(영상|인터뷰|두 편|세 편)[^.\n]{0,15}다시 보|편을 보고|이름은 적지 않")


def main():
    post, session, blog_id = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), sys.argv[3]
    repo = Path(__file__).resolve().parents[2]
    date = post.name[:10]
    out = session / "naver" / date
    out.mkdir(parents=True, exist_ok=True)
    rel = f".\\naver\\{date}"

    meta = json.load(io.open(post / "meta.json", encoding="utf-8"))
    body = io.open(post / "네이버_본문.txt", encoding="utf-8").read().replace("\r\n", "\n").strip("\n")

    # ▶ 주소 줄이 남아 있는 옛 형식이면 [글 끝 링크] 한 줄로 바꾼다
    lines, swapped = [], False
    for ln in body.split("\n"):
        if ln.startswith("▶") and "http" in ln:
            if not swapped:
                lines.append("[글 끝 링크]")
                swapped = True
            continue
        lines.append(ln)
    if "[글 끝 링크]" not in lines:
        sys.exit("본문에 [글 끝 링크] 줄이 없습니다.")
    bad = [ln for ln in lines if BANNED.search(ln)]
    if bad:
        sys.exit("본문에 취재 메모 같은 말이 있습니다. 빼고 다시 실행하십시오:\n- " + "\n- ".join(bad))
    if "[지도]" in lines:
        sys.exit("본문에 [지도] 줄이 있습니다. 지도는 넣지 않습니다(2026-12-21 공지) — 줄을 지우고 다시 실행하십시오.")

    photos = []
    for i, ln in enumerate(lines):
        m = IMG.match(ln)
        if not m:
            continue
        src = post / "images" / m.group(1)
        if not src.exists():
            sys.exit(f"이미지 없음: {src.name}")
        name = f"photo{len(photos) + 1}.png"
        shutil.copyfile(src, out / name)
        photos.append((name, m.group(2), src.name))
        lines[i] = f"[이미지: {name} / 사진 설명: {m.group(2)}]"
    left = [ln for ln in lines if ln.startswith("[이미지") and not IMG.match(ln)]
    if left:
        sys.exit("형식이 다른 이미지 줄: " + left[0])

    banner = post / "images" / "네이버_상담배너.png"
    if not banner.exists():  # 배너는 글마다 같으므로 가장 최근 것을 쓴다
        found = sorted(repo.glob("posts/*/images/네이버_상담배너.png"))
        if not found:
            sys.exit("네이버_상담배너.png 를 찾지 못했습니다.")
        banner = found[-1]
    shutil.copyfile(banner, out / "banner.png")

    utm = f"?utm_source=naver&utm_medium=blog&utm_campaign={post.name}"
    photo_block = "\n".join(f"- {n} : {rel}\\{n}\n  사진 설명: {cap}" for n, cap, _ in photos)
    site_block = "\n".join(f"   - ▶ {t}  →  {u}{utm}" for t, u in SITES)
    tags = " ".join("#" + t for t in meta.get("naver_tags", []))

    text = f"""[네이버 블로그 임시저장 지시문]

아래 글을 네이버 블로그 글쓰기 화면에 새 글로 넣고 '임시저장'까지만 해 주세요.

■ 지켜야 할 것
1. 글을 넣을 곳은 https://blog.naver.com/{blog_id} 블로그입니다. 시작하기 전에 지금 로그인된 네이버 아이디가 {blog_id}인지 확인합니다. 다른 아이디이거나 로그인이 안 돼 있으면 아무것도 하지 말고 멈춰서 알려 줍니다.
2. 작업 도중 다른 브라우저 프로필이나 새 창으로 옮기지 않습니다. 로그인된 그 창에서 끝까지 진행합니다.
3. 로그인·비밀번호·인증번호 입력이 필요하면 멈추고 저에게 넘깁니다.
4. '발행' 버튼은 누르지 않습니다. 임시저장까지만 합니다.
5. 본문 문장은 한 글자도 고치지 않습니다. 순서와 문단 나눔도 이 파일 그대로 둡니다(빈 줄 하나 = 문단 나눔). 문단을 스스로 합치거나 나누지 않습니다.
6. '작성 중인 글이 있습니다' 같은 창이 뜨면 '취소'를 눌러 새 글로 시작합니다. 임시저장 목록에 있는 다른 글은 열거나 지우거나 고치지 않습니다.
7. 화면이 예상과 다르거나 같은 단계가 두 번 실패하면 멈추고, 어디까지 했는지 알려 줍니다. 단, 표시 줄 지우기만 안 되는 경우에는 멈추지 않습니다(아래 '표시 줄 지우는 방법').

■ 제목
{meta["naver_title"]}

■ 본문 넣는 방법
- 아래 '본문' 구역을 위에서부터 순서대로 넣습니다.
- 본문 글자 크기는 15로 맞춥니다. 인용구 안 글자 크기는 기본값 그대로 둡니다.
- '[소제목] '으로 시작하는 줄: 표시 글자를 빼고 넣은 뒤 그 줄에 '소제목' 서식을 적용합니다.
- '[인용구] '로 시작하는 줄부터 다음 빈 줄 전까지: 표시 글자를 빼고 '인용구(라인형, 왼쪽 정렬)' 안에 넣습니다.
- '[이미지: 파일명 / 사진 설명: …]' 줄: 이 표시 줄의 글자는 본문에 입력하지 않습니다. 그 자리에서 바로 아래 '사진 파일'의 해당 파일을 올리고, 사진 아래 설명 칸에 '사진 설명' 문구를 넣습니다. '[글 끝 링크]' 줄도 마찬가지로 글자를 입력하지 않고 그 자리에 해당 내용을 넣습니다.
- 사진 폴더를 열 수 없으면 사진은 건너뛰고 '[이미지: …]' 표시 줄을 그 자리에 그대로 남깁니다. 나머지는 끝까지 진행합니다.
- 표시 줄을 실수로 입력했을 때 지우는 방법: 마우스로 끌어서 고르지 않습니다. 표시 줄 글자 안을 한 번 눌러 커서를 둔 뒤 Home → Shift+End 로 그 줄만 고르고 Delete 를 누릅니다. 위 문장과 붙었으면 바로 Ctrl+Z 로 되돌립니다. 한 번 해서 안 되면 그 표시 줄은 남겨 두고 다음 일(다음 사진·글 끝 링크)로 넘어가 끝까지 진행한 뒤, 남은 표시 줄을 알려 줍니다.
- '[글 끝 링크]' 줄: 그 자리에 아래 '글 끝 링크 넣는 방법'대로 사진 배너와 글자 링크를 넣고 표시 줄을 지웁니다.
- 지도(장소)는 넣지 않습니다. 툴바의 '장소' 기능을 쓰지 않습니다.
- 다 넣은 뒤 '임시저장'을 누르고, 임시저장 목록에서 이 제목이 보이는지 확인합니다.

■ 사진 파일 (이 지시문과 같은 폴더에 있습니다. 모두 {len(photos)}장)
{photo_block}

■ 글 끝 링크 넣는 방법 (주소 글자가 본문에 보이면 안 됩니다)
1. 연락처(운영시간·안내 문장) 아래 자리에 {rel}\\banner.png 사진을 올립니다. 사진 설명은 넣지 않습니다.
2. 그 사진을 선택해 '링크' 기능으로 아래 [상담 신청 주소]를 겁니다.
3. 사진 바로 아래에 다음 네 줄을 넣고, 줄마다 글자 전체에 해당 주소로 링크를 겁니다. 주소 자체는 본문에 적지 않습니다.
   - ▶ 온라인 상담 신청하기 (1~2분)  →  [상담 신청 주소]
{site_block}
4. 링크 카드(미리보기 상자)가 자동으로 생기면 지웁니다. 글자 링크만 남깁니다.

[상담 신청 주소]
{FORM}

■ 태그 (발행 창에서만 넣을 수 있으면 넣지 않습니다)
{tags}

■ 끝나면 알려 줄 것
- 임시저장이 됐는지, 목록에서 제목이 보이는지
- 사진 {len(photos)}장·사진 설명·배너 링크·글자 링크 4개·소제목·인용구 중 넣지 못한 것
- 지도(장소)가 들어가 있지 않은지
- 본문에 '['로 시작하는 표시 줄이나 'http'로 시작하는 주소 글자가 남아 있는지

■ 본문 (이 줄 아래부터 끝까지)
==================================================
""" + "\n".join(lines) + "\n"
    io.open(out / "instruction.txt", "w", encoding="utf-8", newline="\n").write(text)

    print(f"꾸러미: naver/{date}/  (instruction.txt, banner.png, 사진 {len(photos)}장)")
    for n, cap, src in photos:
        print(f"  {n} ← {src} | {cap}")
    print(f"어사이드 대화에 보낼 한 줄: 세션 폴더의 naver\\{date}\\instruction.txt 를 읽고 그대로 해 줘")


if __name__ == "__main__":
    main()
