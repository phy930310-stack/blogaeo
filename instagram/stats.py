"""게시물별 성과 수치를 CSV로 저장한다 (2026-11-30).

    python -X utf8 instagram/stats.py            # instagram/stats/YYYY-MM-DD.csv 저장

- 토큰은 환경 변수 INSTAGRAM_ACCESS_TOKEN만 쓴다. 값은 출력하지 않는다.
- 지금 토큰 권한으로는 좋아요·댓글 수만 나온다.
  도달·저장·공유·시청 시간은 토큰에 instagram_manage_insights 권한이 있어야 한다
  (없으면 해당 칸은 빈칸, 마지막 줄에 "인사이트 권한 없음" 출력).
- 릴스 조회수는 권한 없이도 프로필 릴스 탭에 공개 표시되므로, 권한이 없는 동안에는
  브라우저로 읽어 instagram/stats/ 기준선 파일에 손으로 채운다.
"""
import csv, datetime, io, json, os, sys, urllib.error, urllib.parse, urllib.request

API = "https://graph.facebook.com/v23.0"
IG_USER_ID = os.environ.get("INSTAGRAM_USER_ID", "17841441907625937")
HERE = os.path.dirname(os.path.abspath(__file__))
# 종류별로 요청할 인사이트 지표. 지원하지 않는 지표는 건너뛴다.
METRICS = {
    "REELS": ["reach", "views", "saved", "shares", "total_interactions", "ig_reels_avg_watch_time"],
    "FEED": ["reach", "views", "saved", "shares", "total_interactions", "follows", "profile_visits"],
}
COLS = ["reach", "views", "saved", "shares", "total_interactions", "ig_reels_avg_watch_time", "follows", "profile_visits"]


def get(path, **params):
    params["access_token"] = os.environ["INSTAGRAM_ACCESS_TOKEN"]
    url = f"{API}/{path}?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode("utf-8", "replace")).get("error", {}).get("message", "")
        except Exception:
            msg = f"http {e.code}"
        return {"error": msg[:160]}


def insights(mid, kind):
    out = {}
    d = get(f"{mid}/insights", metric=",".join(METRICS[kind]))
    if "error" in d:  # 한꺼번에 안 되면 하나씩
        if "permission" in d["error"].lower():
            return None
        for m in METRICS[kind]:
            one = get(f"{mid}/insights", metric=m)
            for x in one.get("data", []):
                out[x["name"]] = x["values"][0]["value"]
        return out
    for x in d.get("data", []):
        out[x["name"]] = x["values"][0]["value"]
    return out


def main():
    me = get(IG_USER_ID, fields="username,media_count,followers_count,follows_count")
    if "error" in me:
        sys.exit("계정 조회 실패: " + me["error"])
    rows, after = [], None
    while True:
        p = dict(fields="id,media_product_type,timestamp,like_count,comments_count,permalink,caption", limit=100)
        if after:
            p["after"] = after
        d = get(f"{IG_USER_ID}/media", **p)
        if "error" in d:
            sys.exit("게시물 조회 실패: " + d["error"])
        rows += d.get("data", [])
        after = d.get("paging", {}).get("cursors", {}).get("after")
        if not d.get("paging", {}).get("next"):
            break

    no_perm = False
    today = datetime.date.today().isoformat()
    os.makedirs(os.path.join(HERE, "stats"), exist_ok=True)
    path = os.path.join(HERE, "stats", today + ".csv")
    with io.open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["게시일", "종류", "게시물코드", "좋아요", "댓글"] + COLS + ["캡션 첫 줄"])
        for r in rows:
            kind = "REELS" if r.get("media_product_type") == "REELS" else "FEED"
            ins = {} if no_perm else insights(r["id"], kind)
            if ins is None:
                no_perm, ins = True, {}
            code = r["permalink"].rstrip("/").rsplit("/", 1)[-1]
            first = (r.get("caption") or "").split("\n")[0][:50]
            w.writerow([r["timestamp"][:10], "릴스" if kind == "REELS" else "게시물", code,
                        r.get("like_count", 0), r.get("comments_count", 0)] + [ins.get(c, "") for c in COLS] + [first])
    print(f"@{me.get('username')} 팔로워 {me.get('followers_count')} · 팔로우 {me.get('follows_count')} · 게시물 {len(rows)}")
    print("저장:", os.path.relpath(path))
    if no_perm:
        print("인사이트 권한 없음: 토큰에 instagram_manage_insights를 추가하면 도달·저장·공유 칸이 채워집니다.")


if __name__ == "__main__":
    main()
