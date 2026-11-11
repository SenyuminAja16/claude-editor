# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client>=2.100", "google-auth-oauthlib>=1.2"]
# ///
"""Ambil metrik & retensi video yang sudah tayang langsung dari API (tanpa salin angka dari Studio).

  uv run tools/ambil_metrik.py <folder-video> [<folder-video> ...]          # ringkas + kurva retensi + titik turun per adegan
  uv run tools/ambil_metrik.py <folder-video> --catat 48h|7d|28d                # sekaligus isi meta.json lewat tools/catat_metrik.py

YouTube: YouTube Data API (views/like/komentar, real-time) + YouTube Analytics API (views, engagedViews, durasi tonton rata-rata,
% ditonton, share, subscriber, kurva retensi audienceWatchRatio per 1% durasi). Analytics tertunda ±1–2 hari setelah tayang.
Facebook: Graph /{video}/video_insights (butuh izin read_insights; token Page di ~/.config/stok/facebook-token-<channel>.json).
Izin: login ulang sekali setelah 2026-11-11 (`uv run tools/upload_yt.py login <channel>`, `uv run tools/upload_fb.py login <channel>`).
"Viewed vs swiped away" Shorts tidak tersedia di API → tetap salin manual dari Studio bila perlu.
"""
from __future__ import annotations

import argparse, json, subprocess, sys, urllib.parse, urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from upload_yt import creds  # noqa: E402  (token & izin yang sama dengan upload)

CONF = Path.home() / ".config" / "stok"
GRAPH = "https://graph.facebook.com/v25.0"


def scenes_of(v: Path):
    """[(mulai, selesai, id, narasi)] dari build-id.json + script.json, untuk memetakan titik retensi ke adegan."""
    b = v / "composition" / "build-id.json"
    if not b.exists():
        return []
    t = json.loads(b.read_text())["timing"]
    vo = {s["id"]: s.get("vo", {}).get("id", "") for s in json.loads((v / "composition/script.json").read_text())["scenes"]}
    return [(x["start"], x["start"] + x["dur"], x["id"], vo.get(x["id"], "")) for x in t]


def scene_at(sc, sec):
    return next(((i, n) for a, b, i, n in sc if a <= sec < b), ("?", ""))


def youtube(slug, vid, start, sc, total):
    from googleapiclient.discovery import build
    c = creds(slug)
    out = {}
    st = build("youtube", "v3", credentials=c, cache_discovery=False).videos().list(part="statistics", id=vid).execute()["items"][0]["statistics"]
    out.update(views_live=int(st.get("viewCount", 0)), likes=int(st.get("likeCount", 0)), komentar=int(st.get("commentCount", 0)))
    ya = build("youtubeAnalytics", "v2", credentials=c, cache_discovery=False)
    end = date.today().isoformat()
    try:
        r = ya.reports().query(ids="channel==MINE", startDate=start, endDate=end, filters=f"video=={vid}",
                               metrics="views,engagedViews,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained").execute()
        if r.get("rows"):
            h = [x["name"] for x in r["columnHeaders"]]; row = dict(zip(h, r["rows"][0]))
            out.update(views=row["views"], engaged=row.get("engagedViews"), avd=row["averageViewDuration"], avp=round(row["averageViewPercentage"], 1),
                       share=row["shares"], subs=row["subscribersGained"])
        else:
            print("  YouTube Analytics: data belum tersedia (biasanya tertunda 1–3 hari setelah tayang); views_live = angka langsung")
        rr = ya.reports().query(ids="channel==MINE", startDate=start, endDate=end, filters=f"video=={vid}",
                                dimensions="elapsedVideoTimeRatio", metrics="audienceWatchRatio,relativeRetentionPerformance").execute()
        curve = [(row[0], row[1], row[2]) for row in rr.get("rows", [])]
    except Exception as e:  # izin belum diberikan / data belum ada
        msg = str(e)
        if "accessNotConfigured" in msg or "has not been used" in msg:
            print("  YouTube Analytics API belum diaktifkan di project Google Cloud → aktifkan: "
                  "https://console.developers.google.com/apis/api/youtubeanalytics.googleapis.com/overview")
        elif "insufficient" in msg.lower():
            print("  YouTube Analytics: izin belum ada → login ulang: uv run tools/upload_yt.py login " + slug)
        else:
            print("  YouTube Analytics:", msg[:300])
        curve = []
    if total > 300:   # video panjang: Intro 30 dtk, jam tonton, CTR impresi, trafik dari Shorts (reports/Video panjang Turis Apes.md → Empat pilot)
        try:
            r = ya.reports().query(ids="channel==MINE", startDate=start, endDate=end, filters=f"video=={vid}",
                                   metrics="estimatedMinutesWatched").execute()
            if r.get("rows"):
                out["jam"] = round(r["rows"][0][0] / 60, 1)
            r = ya.reports().query(ids="channel==MINE", startDate=start, endDate=end, filters=f"video=={vid}",
                                   dimensions="insightTrafficSourceType", metrics="views").execute()
            src = {row[0]: row[1] for row in r.get("rows", [])}
            if src:
                out["trafik"] = src
                out["dari_shorts"] = src.get("SHORTS", 0)
        except Exception as e:
            print("  jam/trafik:", str(e)[:200])
        try:   # metrik impresi thumbnail (bila tersedia di akun/API)
            r = ya.reports().query(ids="channel==MINE", startDate=start, endDate=end, filters=f"video=={vid}",
                                   metrics="videoThumbnailImpressions,videoThumbnailImpressionsClickRate").execute()
            if r.get("rows"):
                out["impresi"], ctr = r["rows"][0]
                out["ctr"] = round(ctr * (100 if ctr <= 1 else 1), 2)
        except Exception:
            print("  CTR impresi tidak tersedia lewat API → salin dari YouTube Studio (ctr=…)")
    if curve:
        out["retensi3"] = round(100 * next((w for x, w, _ in curve if x * total >= 3), curve[0][1]), 1)
        if total > 300:
            out["intro"] = round(100 * next((w for x, w, _ in curve if x * total >= 30), curve[-1][1]), 1)
        print("  kurva retensi YouTube (penonton tersisa, dibanding awal):")
        for x, w, rel in curve[:: max(1, len(curve) // 10)]:
            sid, _ = scene_at(sc, x * total)
            print(f"    {x * total:5.1f} dtk  {w * 100:5.1f}%  rel {rel:.2f}  [{sid}]")
        drops = sorted(((curve[i][1] - curve[i + 1][1], curve[i + 1][0]) for i in range(len(curve) - 1)), reverse=True)[:4]
        print("  turun paling tajam:")
        for d, x in drops:
            sid, n = scene_at(sc, x * total)
            print(f"    dtk {x * total:5.1f}  −{d * 100:.1f} poin  [{sid}] {n[:70]}")
    return out


def facebook(slug, vid):
    t = json.loads((CONF / f"facebook-token-{slug}.json").read_text())["page_token"]
    out = {}
    try:
        d = json.loads(urllib.request.urlopen(f"{GRAPH}/{vid}/video_insights?" + urllib.parse.urlencode({"access_token": t}), timeout=30).read())
    except urllib.error.HTTPError as e:
        msg = e.read().decode()
        print("  Facebook insights:", "izin read_insights belum ada → login ulang: uv run tools/upload_fb.py login " + slug if "read_insights" in msg else msg[:200])
        return out
    m = {x["name"]: x["values"][0]["value"] for x in d.get("data", []) if x.get("values")}
    pick = {"fb_reels_total_plays": "views", "blue_reels_play_count": "plays", "post_video_avg_time_watched": "avd_ms",
            "post_impressions_unique": "jangkauan", "post_video_views": "views3", "post_video_social_actions": "aksi"}
    for k, v in m.items():
        if k in pick and not isinstance(v, dict):
            out[pick[k]] = v
    if "avd_ms" in out:
        out["avd"] = round(out.pop("avd_ms") / 1000, 1)
    print("  metrik FB tersedia:", ", ".join(sorted(m))[:300])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="+")
    ap.add_argument("--catat", choices=["48h", "7d", "28d"])
    a = ap.parse_args()
    for vd in a.video:
        v = Path(vd).resolve(); meta = json.loads((v / "meta.json").read_text())
        sc = scenes_of(v); total = sc[-1][1] if sc else 60
        for slug, ch in meta.get("channels", {}).items():
            up = ch.get("uploads", {})
            print(f"\n== {v.name} · {slug}")
            for plat, fn in (("youtube", youtube), ("facebook", facebook)):
                u = up.get(plat) or {}
                if not u.get("id"):
                    continue
                print(f" {plat} {u['id']}")
                res = fn(slug, u["id"], u.get("date") or (date.today() - timedelta(days=7)).isoformat(), sc, total) if plat == "youtube" else fn(slug, u["id"])
                print("  ", res)
                if a.catat and res:
                    keys = {k: res[k] for k in ("views", "avd", "retensi3", "likes", "komentar", "share", "subs", "engaged", "avp", "intro", "jam", "ctr", "dari_shorts") if res.get(k) is not None}
                    if "views" not in keys and "views_live" in res:
                        keys["views"] = res["views_live"]
                    subprocess.run(["python3", str(ROOT / "tools/catat_metrik.py"), str(v), slug, plat, a.catat]
                                   + [f"{k}={x}" for k, x in keys.items()], check=False)


if __name__ == "__main__":
    main()
