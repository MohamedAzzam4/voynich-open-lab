#!/usr/bin/env python3
"""Fetch Beinecke MS 408 page images from the Yale IIIF service.

Why this exists: every visual claim in this repo (herbal, astro, star pigment)
was made against images that were never stored, so none of it could be re-run.
This script pins the source: it caches the IIIF manifest, writes a folio ->
image-id index, downloads a fixed page set at a fixed pixel width, and records
a sha256 for every file.

Usage:
    python3 scripts/fetch_iiif.py                # index + download default set
    python3 scripts/fetch_iiif.py --index-only   # just rebuild the index
    python3 scripts/fetch_iiif.py --folios 68r3 70v --width 2400

Source of truth: https://collections.library.yale.edu/manifests/2002046
(IIIF Presentation 3, 213 canvases, item 2002046, "Cipher manuscript").
Image pattern: https://collections.library.yale.edu/iiif/2/<imageid>/full/<width>,/0/default.jpg
"""
import argparse, hashlib, json, os, sys, time, urllib.request

MANIFEST_URL = "https://collections.library.yale.edu/manifests/2002046"
IIIF = "https://collections.library.yale.edu/iiif/2/{id}/full/{w},/0/default.jpg"
IIIF_FULL = "https://collections.library.yale.edu/iiif/2/{id}/full/full/0/default.jpg"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
IMAGES = os.path.join(ROOT, "images")

# The page set the visual lane actually reads. Herbal, pharma, astro/cosmo,
# the Rosettes fold-out, and all 23 surviving Quire 20 pages.
PAGE_SET = (
    ["1r", "2r", "9r", "17r", "32r", "33r", "38r", "41r", "45r", "53r", "56r", "87v"]
    + ["88r", "88v and 89r", "89v (part) and 90r", "93r", "96r", "99r", "99v",
       "100r", "100v and 101r", "101v (part) and 102r", "102v (part)"]
    + ["57v", "67r", "67v", "68r", "68v", "69r", "69v and 70r", "70v (part)",
       "71r", "71v and 72r", "72v (part)", "73r", "73v"]
    + ["85r (part) (part of 85-86 foldout)", "85v and 86r (foldout)",
       "86v (part) (part of 85-86 foldout)"]
    + ["103r", "103v", "104r", "104v", "105r", "105v", "106r", "106v",
       "107r", "107v", "108r", "108v", "111r", "111v", "112r", "112v",
       "113r", "113v", "114r", "114v", "115r", "115v", "116r", "116v"]
)


def get(url, binary=False, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "voynich-open-lab/instinct-two-visual"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == retries - 1:
                raise
            time.sleep(2 * (i + 1))


def load_manifest():
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, "manifest_2002046.json")
    if os.path.exists(path):
        return json.load(open(path))
    raw = get(MANIFEST_URL)
    json.loads(raw)  # validate before caching
    open(path, "wb").write(raw)
    return json.loads(raw)


def build_index(man):
    rows = []
    for it in man["items"]:
        lab = it.get("label", {})
        lab = lab.get("none") or lab.get("en") or ["?"]
        label = lab[0] if isinstance(lab, list) else str(lab)
        img = None
        for a in it.get("items", []):
            for b in a.get("items", []):
                body = b.get("body", {})
                if isinstance(body, dict) and body.get("type") == "Image":
                    svc = body.get("service", [])
                    if isinstance(svc, dict):
                        svc = [svc]
                    for s in svc:
                        if s.get("type", "").endswith("ImageService2") or s.get("type", "").endswith("ImageService3"):
                            img = s["id"]
                    if img is None:
                        img = body.get("id")
        service = None
        if img:
            service = img.split("/full/")[0].rstrip("/")
            img = service.split("/")[-1]          # bare numeric image id

        rows.append({"canvas_id": it["id"], "folio_label": label, "image_id": img,
                     "service_url": service,
                     "canvas_w": it.get("width"), "canvas_h": it.get("height")})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index-only", action="store_true")
    ap.add_argument("--folios", nargs="*")
    ap.add_argument("--width", type=int, default=1400)
    ap.add_argument("--full", action="store_true", help="full resolution instead of --width")
    a = ap.parse_args()

    man = load_manifest()
    rows = build_index(man)
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, "iiif_index.csv"), "w") as f:
        f.write("canvas_id,folio_label,image_id,service_url,canvas_w,canvas_h\n")
        for r in rows:
            f.write("{canvas_id},{folio_label},{image_id},{service_url},{canvas_w},{canvas_h}\n".format(
                canvas_id=r["canvas_id"],
                folio_label='"%s"' % r["folio_label"].replace('"', "'"),
                image_id=r["image_id"], service_url=r["service_url"],
                canvas_w=r["canvas_w"], canvas_h=r["canvas_h"]))
    print("index: %d canvases -> data/iiif_index.csv" % len(rows))
    if a.index_only:
        return

    by_label = {}
    for r in rows:
        by_label.setdefault(r["folio_label"], []).append(r)
    want = a.folios or PAGE_SET
    os.makedirs(IMAGES, exist_ok=True)
    prov_path = os.path.join(DATA, "image_provenance.json")
    prov = json.load(open(prov_path)) if os.path.exists(prov_path) else {}
    n = 0
    for label in want:
        cand = by_label.get(label)
        if not cand:
            print("MISSING folio label: %r" % label, file=sys.stderr)
            continue
        for k, r in enumerate(cand):
            slug = "".join(c if c.isalnum() else "_" for c in label).strip("_")
            if len(cand) > 1:
                slug += "_%d" % k
            fn = "%s.jpg" % slug
            path = os.path.join(IMAGES, fn)
            url = (IIIF_FULL if a.full else IIIF).format(id=r["image_id"], w=a.width)
            if os.path.exists(path):
                prov[fn] = {"folio_label": label, "url": url, "image_id": r["image_id"],
                            "canvas_id": r["canvas_id"], "width_px": a.width,
                            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()}
                continue
            blob = get(url)
            open(path, "wb").write(blob)
            prov[fn] = {"folio_label": label, "url": url, "image_id": r["image_id"],
                        "canvas_id": r["canvas_id"], "width_px": a.width,
                        "sha256": hashlib.sha256(blob).hexdigest(), "bytes": len(blob)}
            n += 1
    json.dump(prov, open(prov_path, "w"), indent=1, sort_keys=True)
    with open(os.path.join(DATA, "images.sha256"), "w") as f:
        for fn in sorted(prov):
            f.write("%s  images/%s\n" % (prov[fn]["sha256"], fn))
    print("downloaded %d new images, %d total tracked -> data/image_provenance.json" % (n, len(prov)))


if __name__ == "__main__":
    main()
