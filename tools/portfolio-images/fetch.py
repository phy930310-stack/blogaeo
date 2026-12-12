import csv, io, os, re, sys, time, urllib.request
ROOT = sys.argv[1]; PAGES = int(sys.argv[2]) if len(sys.argv) > 2 else 1
BASE = "https://dj-001.sbsgameacademy.com/2025/portfolio/"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
CATS = {"1": "concept", "2": "graphic"}
def get(u, binary=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40)
    b = r.read(); time.sleep(0.6)
    return b if binary else b.decode("utf-8", "replace")
rows = []
for cat, cname in CATS.items():
    os.makedirs(f"{ROOT}/raw/{cname}", exist_ok=True)
    for pg in range(1, PAGES + 1):
        h = get(f"{BASE}portfolio.asp?curPage={pg}&seq=&hidDbType=&category={cat}&ptype=student")
        items = re.findall(r"fnDetail\((\d+),\s*\"(\w+)\"\)", h)
        seen = []
        for seq, db in items:
            if (seq, db) in seen: continue
            seen.append((seq, db))
            page = f"{BASE}portfolio_view.asp?curPage={pg}&seq={seq}&hidDbType={db}&category={cat}&ptype=student"
            try: v = get(page)
            except Exception as e: print("view fail", seq, e); continue
            m = re.search(r'<section id="bo_v_atc">(.*?)</section>', v, flags=re.S)
            sec = m.group(1) if m else ""
            urls = re.findall(r'<img[^>]+src="([^"]+)"', sec)
            urls = [("https:" + u if u.startswith("//") else u).replace("http://", "https://") for u in urls]
            if not urls:
                t = re.findall(r"background-image:url\('([^']+)'\)", sec)
                urls = ["https:" + u if u.startswith("//") else u for u in t[:1]]
            for n, u in enumerate(urls[:4], 1):
                ext = os.path.splitext(u.split("?")[0])[1].lower() or ".jpg"
                if ext not in (".jpg", ".jpeg", ".png", ".gif", ".webp"): continue
                fn = f"raw/{cname}/{seq}_{n}{ext}"
                try:
                    b = get(u, True)
                    if len(b) < 5000: continue
                    open(f"{ROOT}/{fn}", "wb").write(b)
                    rows.append([cname, seq, n, page, u, fn, len(b)])
                except Exception as e: print("img fail", seq, n, e)
        print(cname, "page", pg, "items", len(seen), "rows", len(rows), flush=True)
with io.open(f"{ROOT}/raw_index.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["category", "seq", "n", "source_page", "source_img", "raw_file", "bytes"]); w.writerows(rows)
print("done", len(rows))
