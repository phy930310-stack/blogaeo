"""보관함 원본(raw/)을 블로그용 편집본(edited/)으로 만들고 목록표(index.csv)를 쓴다.

  전체 편집:  python -I -X utf8 edit.py all <ROOT> <폰트.otf>
     - raw_index.csv 의 모든 그림을 가로 1080(작은 것은 그대로)으로 맞추고 왼쪽 아래에 출처 표시를 넣는다
     - 이름 머리띠(가로로 긴 띠)는 자동 제외, overrides.csv 의 자르기·제외·보류·확인 표시를 반영
     - index.csv 의 '사용한 글' 칸은 다시 돌려도 보존된다
  모음판:     python -I -X utf8 edit.py sheet <ROOT> <분류> <시작> <장수> <출력.jpg> [상태]
     - 편집본을 번호와 함께 한 장에 모아 눈으로 확인할 때 쓴다

overrides.csv (이 폴더, 이름 없이 작품 번호만): category,key,action,value,reason
  action = crop(value: l,t,r,b 0~1 비율) | skip(제외) | hold(보류) | ok(눈으로 확인함)
"""
import csv, io, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = "SBS아카데미게임학원 대전점 · 수강생 포트폴리오"
LABELS = {"teacher": "SBS아카데미게임학원 대전점 · 강사 작품", "ipsi": "SBS아카데미게임학원 대전점 · 입시 합격작 안내"}
HEAD = ["id", "분류", "편집본", "가로", "세로", "원본", "출처 페이지", "상태", "메모", "사용한 글"]
Image.MAX_IMAGE_PIXELS = 300_000_000


def overrides():
    p = f"{HERE}/overrides.csv"; d = {}
    if os.path.exists(p):
        for r in csv.DictReader(io.open(p, encoding="utf-8-sig")):
            d.setdefault((r["category"], r["key"]), []).append((r["action"], r["value"], r["reason"]))
    return d


def is_strip(w, h):
    return w / max(h, 1) > 2.6 and h < 700  # 이름·작품명이 적힌 머리띠(1920x526, 1050x230 등)


def stamp(im, label, font):
    fs = max(16, round(im.width * 0.024)); f = ImageFont.truetype(font, fs)
    d = ImageDraw.Draw(im, "RGBA"); tw = d.textlength(label, font=f); pad = round(fs * 0.6)
    x0, y0 = pad, im.height - fs - pad * 3
    d.rounded_rectangle((x0, y0, x0 + tw + pad * 2, y0 + fs + pad * 1.4), radius=round(fs * 0.5), fill=(20, 26, 60, 170))
    d.text((x0 + pad, y0 + pad * 0.55), label, font=f, fill=(255, 255, 255, 235))


def build_all(root, font):
    old = {}
    p = f"{root}/index.csv"
    if os.path.exists(p):
        for r in list(csv.reader(io.open(p, encoding="utf-8-sig")))[1:]:
            if len(r) >= 10 and r[9]: old[os.path.normpath(r[5])] = r[9]
    ov = overrides(); out = []; cnt = {}
    rows = list(csv.DictReader(io.open(f"{root}/raw_index.csv", encoding="utf-8-sig")))
    for k, r in enumerate(rows, 1):
        cat, key = r["category"], f'{r["seq"]}_{r["n"]}'
        acts = ov.get((cat, key), []); used = old.get(os.path.normpath(r["raw_file"]), "")
        pid = f"{cat}_{key}"; fn = f"edited/{cat}/{pid}.jpg"
        skip = next((a for a in acts if a[0] == "skip"), None)
        try:
            src = Image.open(f"{root}/{r['raw_file']}"); frames = getattr(src, "n_frames", 1)
            w0, h0 = src.size
            if skip or is_strip(w0, h0):
                out.append([pid, cat, "", w0, h0, r["raw_file"], r["source_page"], "제외", skip[2] if skip else "이름 머리띠", used]); continue
            im = src.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); im = bg
        except Exception as e:
            out.append([pid, cat, "", "", "", r["raw_file"], r["source_page"], "제외", f"열 수 없음: {str(e)[:40]}", used]); continue
        memo = []
        crop = next((a for a in acts if a[0] == "crop"), None)
        if crop:
            b = [float(x) for x in crop[1].split(",")]
            im = im.crop((int(b[0] * im.width), int(b[1] * im.height), int(b[2] * im.width), int(b[3] * im.height))); memo.append("이름 패널 잘라냄")
        small = im.width < 600
        if im.width > 1080: im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
        if frames > 1: memo.append("움직이는 그림(첫 장면만)")
        if im.height / im.width > 2.6: memo.append("세로로 김 — 쓸 때 잘라 쓰기")
        stamp(im, LABELS.get(cat, LABEL), font)
        os.makedirs(f"{root}/edited/{cat}", exist_ok=True); im.save(f"{root}/{fn}", quality=88)
        hold = next((a for a in acts if a[0] == "hold"), None)
        status = "보류" if hold else ("사용 가능" if any(a[0] == "ok" for a in acts) else ("작음" if small else "확인 전"))
        if hold: memo.append(hold[2])
        out.append([pid, cat, fn, im.width, im.height, r["raw_file"], r["source_page"], status, " / ".join(memo), used])
        cnt[(cat, status)] = cnt.get((cat, status), 0) + 1
        if k % 300 == 0: print(k, "/", len(rows), flush=True)
    with io.open(p, "w", encoding="utf-8-sig", newline="") as fo:
        w = csv.writer(fo); w.writerow(HEAD); w.writerows(out)
    for key in sorted(cnt): print(key, cnt[key])
    print("제외", sum(1 for o in out if o[7] == "제외"), "/ 전체", len(out))


def sheet(root, cat, start, count, outp, status=None):
    rows = [r for r in list(csv.reader(io.open(f"{root}/index.csv", encoding="utf-8-sig")))[1:]
            if r[1] == cat and r[2] and not r[9] and (status is None or r[7] == status)]
    part = rows[start:start + count]; T, cols = 300, 6
    sh = Image.new("RGB", (cols * T, max(1, (len(part) + cols - 1) // cols) * (T + 20)), "white"); d = ImageDraw.Draw(sh)
    for k, r in enumerate(part):
        im = Image.open(f"{root}/{r[2]}"); im.thumbnail((T - 6, T - 6)); x, y = (k % cols) * T, (k // cols) * (T + 20)
        sh.paste(im, (x + (T - im.width) // 2, y + (T - im.height) // 2)); d.text((x + 4, y + T + 3), f"{r[0]} {r[3]}x{r[4]}", fill="black")
    sh.save(outp, quality=82); print(f"{cat}: {len(rows)}장 중 {start}~{start + len(part) - 1} → {outp}")


if __name__ == "__main__":
    if sys.argv[1] == "all": build_all(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "sheet": sheet(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7] if len(sys.argv) > 7 else None)
