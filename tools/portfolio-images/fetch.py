"""학원 홈페이지 포트폴리오 게시판 전체를 images/portfolio/raw/ 로 받는다(이어받기 가능).

사용: python -I -X utf8 tools/portfolio-images/fetch.py <images/portfolio 절대경로> [분류,분류…]
- 학생 작품 6개 분류 + 강사작품 + 입시합격작 안내 페이지 그림
- 이미 받은 파일·이미 읽은 작품은 건너뛴다(items.jsonl에 기록)
- 수강생 이름이 들어간 글 제목은 저장하지 않는다
"""
import csv, io, json, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = sys.argv[1]
ONLY = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
SITE = "https://dj-001.sbsgameacademy.com"
BASE = SITE + "/2025/portfolio/"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
CATS = {"1": "concept", "2": "graphic", "3": "design", "4": "programming", "5": "team", "6": "emoticon"}
EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp")
MAX_IMG = 12


def quote(u):
    if u.startswith("//"): u = "https:" + u
    if u.startswith("/"): u = SITE + u
    u = u.replace("http://", "https://")
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path, safe="/%"), urllib.parse.quote(p.query, safe="=&%"), ""))


def get(u, binary=False, tries=3):
    for k in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(quote(u), headers=UA), timeout=45).read()
            time.sleep(0.25)
            return b if binary else b.decode("utf-8", "replace")
        except Exception as e:
            err = e; time.sleep(1.5 * (k + 1))
    raise err


def save_img(args):
    u, path = args
    if os.path.exists(path) and os.path.getsize(path) > 3000: return os.path.getsize(path)
    try:
        b = get(u, True)
        if len(b) < 3000: return 0
        with open(path, "wb") as f: f.write(b)
        return len(b)
    except Exception as e:
        print("img fail", u[-60:], str(e)[:60], flush=True); return 0


def view_images(v):
    m = re.search(r'<section id="bo_v_atc">(.*?)</section>', v, flags=re.S)
    sec = m.group(1) if m else ""
    urls = re.findall(r'<img[^>]+src="([^"]+)"', sec)
    if not urls: urls = re.findall(r"background-image:url\('([^']+)'\)", sec)[:1]
    vids = re.findall(r'<iframe[^>]+src="([^"]+)"', sec) + re.findall(r'<video[^>]+src="([^"]+)"', sec)
    out = []
    for u in urls:
        if os.path.splitext(u.split("?")[0])[1].lower() in EXTS and u not in out: out.append(u)
    return out[:MAX_IMG], vids


done = {}
JL = f"{ROOT}/items.jsonl"
if os.path.exists(JL):
    for line in io.open(JL, encoding="utf-8"):
        try: d = json.loads(line); done[(d["category"], d["key"])] = d
        except Exception: pass
jl = io.open(JL, "a", encoding="utf-8")
pool = ThreadPoolExecutor(3)


def handle(cname, key, page):
    if (cname, key) in done: return
    try: v = get(page)
    except Exception as e: print("view fail", cname, key, str(e)[:60], flush=True); return
    urls, vids = view_images(v)
    jobs, files = [], []
    for n, u in enumerate(urls, 1):
        ext = os.path.splitext(u.split("?")[0])[1].lower()
        fn = f"raw/{cname}/{key}_{n}{ext}"; jobs.append((u, f"{ROOT}/{fn}")); files.append([n, u, fn])
    sizes = list(pool.map(save_img, jobs))
    d = {"category": cname, "key": key, "page": page, "videos": vids,
         "images": [{"n": f[0], "src": f[1], "file": f[2], "bytes": s} for f, s in zip(files, sizes) if s]}
    done[(cname, key)] = d; jl.write(json.dumps(d, ensure_ascii=False) + "\n"); jl.flush()


for cat, cname in CATS.items():
    if ONLY and cname not in ONLY: continue
    os.makedirs(f"{ROOT}/raw/{cname}", exist_ok=True)
    pg, total, size = 1, None, 16
    while True:
        try: h = get(f"{BASE}portfolio.asp?curPage={pg}&seq=&hidDbType=&category={cat}&ptype=student")
        except Exception as e: print("list fail", cname, pg, e, flush=True); break
        if total is None:
            total = int((re.findall(r'totCount = "(\d+)"', h) or ["0"])[0]); size = int((re.findall(r'pageSize = "(\d+)"', h) or ["16"])[0])
        items = list(dict.fromkeys(re.findall(r"fnDetail\((\d+),\s*\"(\w+)\"\)", h)))
        if not items: break
        for seq, db in items:
            handle(cname, seq, f"{BASE}portfolio_view.asp?curPage={pg}&seq={seq}&hidDbType={db}&category={cat}&ptype=student")
        print(cname, f"page {pg}/{-(-total // size)}", "items so far", sum(1 for k in done if k[0] == cname), flush=True)
        if pg * size >= total: break
        pg += 1

if not ONLY or "teacher" in ONLY:
    os.makedirs(f"{ROOT}/raw/teacher", exist_ok=True)
    h = get(BASE + "portfolio_tch.asp")
    links = list(dict.fromkeys(re.findall(r"fnDetail\((\d+),\s*['\"](\w+)['\"]\)", h)))
    for k, (seq, db) in enumerate(links, 1):
        handle("teacher", seq, f"{BASE}portfolio_view.asp?seq={seq}&hidDbType={db}&ptype=teacher")
        if k % 20 == 0: print("teacher", k, "/", len(links), flush=True)

if not ONLY or "ipsi" in ONLY:
    os.makedirs(f"{ROOT}/raw/ipsi", exist_ok=True)
    page = SITE + "/2025/curriculum/college/ipsi-portfolio.asp"
    if ("ipsi", "page2") not in done:
        h = get(page)
        urls = [u for u in dict.fromkeys(re.findall(r"[\"'(]([^\"'()\s]+\.(?:jpg|jpeg|png|webp|gif))", h)) if "ipsi-portfolio" in u.lower() or "/board/Files/" in u]
        urls = [u for u in urls if "SearchBanner" not in u and os.path.splitext(u.split("?")[0])[1].lower() in EXTS]
        files = [[n, u, f"raw/ipsi/page_{n}{os.path.splitext(u.split('?')[0])[1].lower()}"] for n, u in enumerate(urls, 1)]
        sizes = list(pool.map(save_img, [(f[1], f"{ROOT}/{f[2]}") for f in files]))
        d = {"category": "ipsi", "key": "page2", "page": page, "videos": [],
             "images": [{"n": f[0], "src": f[1], "file": f[2], "bytes": s} for f, s in zip(files, sizes) if s]}
        done[("ipsi", "page2")] = d; jl.write(json.dumps(d, ensure_ascii=False) + "\n"); jl.flush()

jl.close()
with io.open(f"{ROOT}/raw_index.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["category", "seq", "n", "source_page", "source_img", "raw_file", "bytes"])
    for (cname, key), d in done.items():
        for im in d["images"]: w.writerow([cname, key, im["n"], d["page"], im["src"], im["file"], im["bytes"]])
n_img = sum(len(d["images"]) for d in done.values()); n_vid = sum(len(d["videos"]) for d in done.values())
print("DONE items", len(done), "images", n_img, "video links", n_vid, flush=True)
