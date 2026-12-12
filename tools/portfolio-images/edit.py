import csv, io, os, sys
from PIL import Image, ImageDraw, ImageFont
FONT = sys.argv[1]
USE = {  # (category, seq_n): (crop box as fractions or None, note)
 "concept": {"15897_2":None,"15897_3":None,"15897_4":None,"15899_1":None,"15899_2":None,"15895_1":None,
             "15970_1":(0,0,0.735,1),"15704_2":None,"15948_1":None,"15955_1":None,"15947_1":None},
 "graphic": {k:None for k in ["15823_2","15823_4","15651_1","15651_2","15651_3","15306_2","15306_3","15306_4",
             "15942_3","15942_4","13442_2","13442_3","13442_4","13135_1","13135_2","13135_3","13135_4",
             "14026_2","14026_3","14026_4","14025_2","14025_3","13971_1","13189_1"]},
}
SKIP = {"13467_1":"노출이 많은 차림","13467_2":"노출이 많은 차림","15746_1":"선정적으로 보일 수 있는 구도","13843_1":"작품 제목·이름 패널",
 "15952_1":"작품 제목 글자","15704_1":"작품 제목 글자","15704_3":"캐릭터 이름 글자","15678_1":"게임 제목 화면","15304_1":"글자 많은 설정표(작음)",
 "13319_1":"작품 제목 글자","15897_1":"이름이 적힌 머리띠","15823_3":"화면이 너무 어두움","15651_4":"화면이 너무 어두움","15942_2":"노출이 있는 구도",
 "14025_4":"노출이 있는 구도","15930_2":"기존 게임 캐릭터 팬아트","15930_3":"기존 게임 캐릭터 팬아트","15930_4":"기존 게임 캐릭터 팬아트",
 "15581_2":"기존 게임 캐릭터 팬아트","15581_3":"기존 게임 캐릭터 팬아트","15581_4":"기존 게임 캐릭터 팬아트","15771_1":"기존 게임 캐릭터 팬아트로 보임","15941_1":"출처 불분명(작음)"}
LABEL = "SBS아카데미게임학원 수강생 포트폴리오"
rows = list(csv.DictReader(io.open("raw_index.csv", encoding="utf-8-sig")))
os.makedirs("edited", exist_ok=True)
out = []; cnt = {"concept":0,"graphic":0}
for r in rows:
    key = f'{r["seq"]}_{r["n"]}'; cat = r["category"]
    if key not in USE[cat]:
        reason = SKIP.get(key) or ("이름이 적힌 머리띠" if True else "")
        out.append([ "", cat, "", "", "", r["raw_file"], r["source_page"], "제외", reason, ""]); continue
    im = Image.open(r["raw_file"]).convert("RGB")
    box = USE[cat][key]
    if box: im = im.crop((int(box[0]*im.width), int(box[1]*im.height), int(box[2]*im.width), int(box[3]*im.height)))
    small = im.width < 900
    W = 1080 if not small else im.width
    if im.width != W: im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    fs = max(18, round(im.width * 0.024)); f = ImageFont.truetype(FONT, fs)
    d = ImageDraw.Draw(im, "RGBA"); tw = d.textlength(LABEL, font=f); pad = round(fs * 0.6)
    x0, y0 = pad, im.height - fs - pad * 3
    d.rounded_rectangle((x0, y0, x0 + tw + pad * 2, y0 + fs + pad * 1.4), radius=round(fs*0.5), fill=(20, 26, 60, 170))
    d.text((x0 + pad, y0 + pad * 0.55), LABEL, font=f, fill=(255, 255, 255, 235))
    cnt[cat] += 1; pid = f"{cat}_{cnt[cat]:02d}"; fn = f"edited/{pid}.jpg"
    im.save(fn, quality=90)
    out.append([pid, cat, fn, im.width, im.height, r["raw_file"], r["source_page"], "작음" if small else "사용 가능", "오른쪽 이름 패널 잘라냄" if box else "", ""])
with io.open("index.csv", "w", encoding="utf-8-sig", newline="") as fo:
    w = csv.writer(fo); w.writerow(["id","분류","편집본","가로","세로","원본","출처 페이지","상태","메모","사용한 글"]); w.writerows(out)
print(cnt, len(out))
# 확인용 모음판
its = [o for o in out if o[0]]
T = 300; cols = 7; rws = (len(its) + cols - 1) // cols
sheet = Image.new("RGB", (cols * T, rws * (T + 20)), "white"); dd = ImageDraw.Draw(sheet)
for k, o in enumerate(its):
    im = Image.open(o[2]); im.thumbnail((T - 6, T - 6)); x, y = (k % cols) * T, (k // cols) * (T + 20)
    sheet.paste(im, (x + (T - im.width)//2, y + (T - im.height)//2)); dd.text((x + 4, y + T + 3), f"{o[0]} {o[3]}x{o[4]}", fill="black")
sheet.save(sys.argv[2], quality=85); print(sheet.size)
