"""Small web copies for the "about" pop-up:  python blender/make_about.py   (needs Pillow)
Our own pictures go to preview/about (published). Anything that contains an archive photograph goes to
preview/about/archive: the rights are not settled (published by the owner's decision, easy to remove)."""
import json
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "blender", "preview", "about")
ARCH = os.path.join(OUT, "archive")


def at(*parts):
    return os.path.join(ROOT, *parts)


def save(im, path, width=900, q=78):
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(path, "WEBP", quality=q, method=6)


def stack(photo, render, path):
    """Photograph above, our render below, same camera."""
    a, b = Image.open(photo).convert("RGB"), Image.open(render).convert("RGB")
    b = b.resize((a.width, round(b.height * a.width / b.width)), Image.LANCZOS)
    s = Image.new("RGB", (a.width, a.height + b.height + 10), (244, 234, 208))
    s.paste(a, (0, 0))
    s.paste(b, (0, a.height + 10))
    save(s, path)


# the slider of the research step: file, crop (left, top, right, bottom) or None, Hebrew and English caption
R, U, C = ("data", "research_images"), ("data", "research_images", "update"), ("BTS", "video", "sources", "commons")
REFS = [
    (R + ("3623f3ae-image.jpg",), None, "מודעת העירייה לחנוכת הכיכר, ינואר 1938", "The municipal notice of the opening, January 1938"),
    (R + ("8b6bf3ac-image.jpg",), None, "מבט אווירי מתקופת הבנייה, ממנו התחלנו למדוד", "From the air while still building: where the measuring began"),
    (R + ("1f104776-image.jpg",), None, "הבריכה עוד בלי סילון", "The pool before the jet"),
    (R + ("01bf39fb-image.jpg",), None, "מבט מגג: מדשאות, דקלים צעירים וספסלים", "From a roof: lawns, young palms and benches"),
    (R + ("93546962-image.jpg",), (532, 50, 1848, 935), "מיומן הקולנוע, 1938: דקל צעיר מול בניין", "From the newsreel, 1938: a young palm before a house"),
    (R + ("13db2d5b-image.jpg",), (532, 50, 1848, 935), "מיומן הקולנוע, 1938: הספסלים הלבנים", "From the newsreel, 1938: the white benches"),
    (R + ("df13da2d-image.jpg",), (532, 50, 1848, 935), "מיומן הקולנוע, 1938: גדר חיה, פנס ושביל", "From the newsreel, 1938: hedge, lamp and path"),
    (R + ("3bf03188-image.jpg",), (532, 50, 1848, 935), "מיומן הקולנוע, 1938: המזרקה בלילה", "From the newsreel, 1938: the fountain at night"),
    (R + ("608ddd14-1000063135.jpg",), None, "הסילון והקהל סביבו", "The jet and the crowd around it"),
    (R + ("fc338997-1000063134.jpg",), None, "הגדר, הערוגות והרחוב שמעבר", "The fence, the beds and the street beyond"),
    (U + ("kikar_norz.jpg",), None, "הגדר ההיקפית, הפנסים ובית המרקחת", "The outer fence, the lamps and the pharmacy"),
    (U + ("MAT-22292-DIZ.jpg",), None, "מקרוב: ספסלים, עגלות ומגרש שעוד לא נבנה", "Closer: benches, prams and a lot not yet built"),
    (U + ("B9-48_2259bcdc-5fe4-41cc-8f29-d184b78f4ee4.jpg",), None, "מגובה הרחוב: רוחב הכביש ובנייני הטבעת", "At street level: the width of the road and the ring"),
    (R + ("1568c431-image.jpg",), (275, 60, 970, 1030), "מרפסת מעוגלת והרחוב שמתחתיה", "A curved balcony and the street below"),
    (C + ("3_matson.jpg",), None, "צלמי Matson, בין 1940 ל־1946. נחלת הכלל", "Matson Photo Service, 1940 to 1946. Public domain"),
    (C + ("5_1941.png",), None, "יום החייל, 1941 עד 1943. נחלת הכלל", "Soldiers' Day, 1941 to 1943. Public domain"),
    (R + ("219fab55-image.jpg",), None, "תצלום מאוחר יותר, שימש להתאמת המצלמה", "A later photograph, used to match the camera"),
    (R + ("cb886b32-image.jpg",), None, "מבט אווירי מאוחר: הכביש ומבנה הרחובות", "A later view from the air: the road and the streets"),
]


def refs():
    out = os.path.join(ARCH, "ref")
    os.makedirs(out, exist_ok=True)
    listed = []
    for n, (parts, crop, he, en) in enumerate(REFS, 1):
        im = Image.open(at(*parts))
        if crop:
            im = im.crop(crop)
        im = im.convert("RGB")
        im.thumbnail((900, 900), Image.LANCZOS)
        im.save(os.path.join(out, "%02d.webp" % n), "WEBP", quality=76, method=6)
        listed.append({"file": "%02d.webp" % n, "he": he, "en": en})
    with open(os.path.join(out, "list.json"), "w", encoding="utf-8") as f:
        json.dump(listed, f, ensure_ascii=False, indent=1)
    print(len(listed), "research pictures written to", out)


if __name__ == "__main__":
    os.makedirs(ARCH, exist_ok=True)
    refs()
    save(Image.open(at("data", "comparisons", "ring_buildings_map.png")), os.path.join(OUT, "map.webp"), 800)
    massing = next(f for f in os.listdir(at("BTS")) if "205021" in f)
    save(Image.open(at("BTS", massing)), os.path.join(OUT, "massing.webp"))
    save(Image.open(at("data", "comparisons", "sketches", "grid2.jpg")), os.path.join(OUT, "early.webp"))
    save(Image.open(at("blender", "preview", "hero_in.jpg")), os.path.join(OUT, "render.webp"))
    stack(at("data", "research_images", "update", "MAT-22292-DIZ.jpg"), at("blender", "preview", "mat.png"),
          os.path.join(ARCH, "compare_square.webp"))
    stack(at("data", "research_images", "219fab55-image.jpg"), at("blender", "preview", "esther.png"),
          os.path.join(ARCH, "compare_cinema.webp"))
    save(Image.open(at("data", "comparisons", "overlay_219.jpg")), os.path.join(ARCH, "measure.webp"))
    for name, photo, colour in (("colour_square", "608ddd14-1000063135.jpg", "608ddd14_wide.webp"),
                                ("colour_street", "fc338997-1000063134.jpg", "fc338997.webp")):
        stack(at("data", "research_images", photo), at("data", "research_images", "colorized_ai", colour), os.path.join(ARCH, name + ".webp"))
    for name, source in (("corners", ("corners-compare.jpg",)), ("facades", ("facades-compare.jpg",)),
                         ("grid_square", ("sketches", "mat_grid.png")), ("grid_cinema", ("sketches", "grid219.png"))):
        save(Image.open(at("data", "comparisons", *source)), os.path.join(ARCH, name + ".webp"))
    save(Image.open(at("data", "comparisons", "facelift_v3_all_views.jpg")), os.path.join(OUT, "facelift.webp"), 900, 72)
    # yuval.webp (the creator's picture) was taken from their own site and is kept as is
    print("about pictures written to", OUT)
