"""Public copies of the two working pages, linked from "about" under the creation process:
  preview/shops/  -> preview/showcase-shops/    the shopfronts and their signs
  preview/people/ -> preview/showcase-people/   every figure of the square on its own
The working pages are not changed. The copies add a short explanation (Hebrew, English with ?lang=en) and a way
back to the square, the shop drawings are packed as JPEG, and the "to fix" marking of the figures page is left out.
Run after either working page changes:  python blender/make_showcase.py"""
import glob, json, os, shutil

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW = os.path.join(HERE, "preview")


def read(path):
    return open(path, encoding="utf-8").read()


def write(path, text):
    open(path, "w", encoding="utf-8", newline="\n").write(text)


def rep(text, old, new):
    assert text.count(old) == 1, (old[:70], text.count(old))
    return text.replace(old, new)


STYLE = """<style>
  .story { margin: 0 auto; padding: 18px 20px 20px; width: min(100% - 2rem, 62rem); box-sizing: border-box; border-radius: 14px; background: #1d2a5a; color: #fff; font: 400 .98rem/1.65 "Heebo", "Segoe UI", Arial, sans-serif; }
  .story h2 { margin: 0 0 8px; font-size: 1.35rem; line-height: 1.3; color: #f3dfa8; }
  .story p { margin: 0 0 10px; color: rgba(255,255,255,.9); }
  .story ul { margin: 0 0 14px; padding-inline-start: 1.1rem; display: grid; gap: 5px; }
  .story b { color: #f3dfa8; }
  .story a { color: #f3dfa8; }
  .story .back { display: inline-block; padding: 9px 22px; border-radius: 999px; background: #f4ead0; color: #1d2a5a; font-weight: 700; text-decoration: none; }
  .story [hidden] { display: none; }
</style>
"""


def story(he, en):
    """The explanation box, in both languages; the way back keeps the language."""
    def side(lang, direction, words, back):
        title, lead, points, tail = words
        items = "".join("<li><b>%s</b> %s</li>" % p for p in points)
        return ('<div lang="%s" dir="%s" data-lang="%s"%s><h2>%s</h2><p>%s</p><ul>%s</ul>%s<a class="back" href="../site/?lang=%s">%s</a></div>'
                % (lang, direction, lang, "" if lang == "he" else " hidden", title, lead, items, tail, lang, back))
    return ('<section class="story">' + side("he", "rtl", he, "חזרה לכיכר") + side("en", "ltr", en, "Back to the square")
            + """</section>
<script>
  if (/[?&]lang=en\\b/.test(location.search)) document.querySelectorAll(".story [data-lang]").forEach((d) => { d.hidden = d.dataset.lang !== "en"; });
</script>
""")


SHOPS = story(
    ("איך נבנו החנויות", "כל ההיקף של הכיכר מלא בחנויות, ובכל זאת האתר נשאר קל בטלפון. כך זה עובד:",
     [("ציור לכל עסק.", "20 חזיתות שצוירו בבינה מלאכותית בסגנון אחד, ונכנסות לתא בבניין בפרופורציה שלהן, בלי מתיחה."),
      ("שלט בנפרד.", "השלטים נכתבים בקוד ולא בתוך הציור. העברית יוצאת מדויקת, ושם מתחלף בלי לצייר מחדש."),
      ("שימוש חוזר.", "אותו ציור משרת כמה תאים, כל אחד עם שלט אחר."),
      ("בלי חדרים בתלת־ממד.", "ציור שטוח מאחורי העמודים נותן עומק מהרחוב, בלי המשקל של פנים אמיתיים.")],
     "<p>מעל כל חנות מוצג עיצוב מורחב של השלט, ובסצנה עצמה הוא פשוט יותר. איזו חנות עמדה איפה, רוב השמות והצבעים הם פרשנות.</p>"),
    ("How the shops were made", "The whole ring of the square is lined with shops, and the site still runs lightly on a phone. This is how:",
     [("One drawing per business.", "20 shopfronts drawn with AI in one style, fitted into the building's bays in their own proportions, never stretched."),
      ("Signs apart.", "The signs are typeset by code, not painted into the drawing. The Hebrew comes out exact, and a name changes without redrawing."),
      ("Reuse.", "One drawing serves several bays, each with its own sign."),
      ("No 3D interiors.", "A flat drawing behind the columns reads as depth from the street, without the weight of real rooms.")],
     "<p>Above each shop is an extended design of its sign; in the scene it is simpler. Which shop stood where, most of the names and the colours are interpretation. The catalogue below is in Hebrew.</p>"))

CREDIT = " ".join('<a href="https://polyfork.dev/asset/%s" target="_blank" rel="noopener"><bdi>%s</bdi></a>%s' % (slug, name, sep)
                  for slug, name, sep in [("audience-gentleman-base", "Audience gentleman", ","), ("human-vest-shorts-base", "Human vest shorts", ","),
                                          ("taverna-waiter-base", "Taverna waiter", ","), ("older-woman-with-a-basket-base", "Older woman with a basket", ","),
                                          ("teen-audience-member-base", "Teen audience member", ","), ("child-at-the-fun-fair-base", "Child at the fun fair", "")])
CC = '<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener"><bdi>CC BY 4.0</bdi></a>'
PEOPLE = story(
    ("איך נבנו הדמויות", "כל האנשים בכיכר יצאו משישה דגמים פתוחים. כך הפכנו אותם לתושבי 1938:",
     [("בסיס אחד, הרבה אנשים.", "צביעה מחדש מפלטה אחת, הסרת אביזרים מודרניים והוספת כובעים. הצבעים הם פרשנות."),
      ("קלות לטלפון.", "פחות משולשים, ומפת צבעים קטנה אחת לכל הדמויות."),
      ("תנועה בלי שלד.", "הליכה ורכיבה נשמרות כמחזור של תנוחות שהאתר מדפדף ביניהן."),
      ("בדיקה אחת אחת.", "העמוד הזה מציג כל דמות לבד, כדי לסובב, לבדוק ולתקן לפני שהיא נכנסת לכיכר.")],
     "<p>מבוסס על %s מאת <a href=\"https://polyfork.dev\" target=\"_blank\" rel=\"noopener\"><bdi>Polyfork</bdi></a>, ברישיון %s. הדגמים שונו.</p>" % (CREDIT, CC)),
    ("How the figures were made", "Everyone in the square came out of six openly licensed models. This is how they became people of 1938:",
     [("One base, many people.", "Repainted from one palette, modern props removed, period hats added. The colours are interpretation."),
      ("Light on phones.", "Fewer triangles, and one small colour map for all the figures."),
      ("Movement without a skeleton.", "Walking and cycling are stored as a ring of poses that the site steps through."),
      ("Checked one by one.", "This page shows every figure alone, to turn it, check it and fix it before it joins the square.")],
     "<p>Based on %s by <a href=\"https://polyfork.dev\" target=\"_blank\" rel=\"noopener\"><bdi>Polyfork</bdi></a>, licensed %s. The models were changed. The labels below are in Hebrew.</p>" % (CREDIT, CC)))


VEHICLES = story(
    ("איך נבנו הרכבים", "התנועה סביב הכיכר היא חלק מהאווירה. כך נולדו כלי הרכב:",
     [("לפי תצלומים.", "נאספו תמונות רפרנס מאותן שנים, והצורות נבנו לפיהן."),
      ("בנייה ב־Blender.", "כל רכב מתחיל בצללית צד פשוטה שמקבלת עובי, ופינותיה מעוגלות."),
      ("החלקה ושיפור.", "הפינות הוחלקו ונוספו פרטים: כנפיים, גלגלים, פנסים ושלט."),
      ("קלים לטלפון.", "מעט משולשים וכמה צבעים אחידים. בסצנה הם נוסעים סביב הכיכר.")],
     "<p>\"המעביר\" היה קואופרטיב האוטובוסים של תל אביב. צורת הכיתוב, הצבעים והפרטים הם פרשנות.</p>"),
    ("How the vehicles were made", "The traffic round the square is part of its feel. This is how the vehicles came to be:",
     [("From photographs.", "Reference pictures from those years were collected, and the shapes follow them."),
      ("Built in Blender.", "Each starts as a simple side profile given a width, with its edges rounded."),
      ("Smoothed and improved.", "Edges were smoothed and details added: fenders, wheels, lamps and lettering."),
      ("Light on phones.", "Few triangles and a handful of plain colours. In the scene they drive round the square.")],
     "<p>HaMaavir was the bus cooperative of Tel Aviv. The lettering, the colours and the details are interpretation.</p>"))
VEHICLE_NAMES = {"car_bus_city": ("אוטובוס עירוני", "City bus"), "car_bus": ("אוטובוס עם מטען על הגג", "Bus with a roof rack"),
                 "car_sedan": ("מכונית ארבע דלתות", "Four-door saloon"), "car_coupe": ("מכונית קופה", "Coupe"), "car_van": ("מסחרית", "Van"),
                 "car_truck": ("משאית", "Lorry"), "car_cart": ("עגלה וסוס", "Horse and cart"), "cycle_a": ("אופניים", "Bicycle"),
                 "kidbike_a": ("אופני ילדים", "Child's bicycle"), "pram_a": ("עגלת תינוק", "Pram")}
PAINTS = {"car_black": ("שחור", "black"), "car_cream": ("קרם", "cream"), "car_green": ("ירוק", "green"), "car_grey": ("אפור", "grey"),
          "car_maroon": ("בורדו", "maroon"), "car_navy": ("כחול כהה", "navy"), "bus_blue": ("כחול", "blue")}


def vehicles():
    """Pictures come from make_vehicle_shots.py."""
    out = os.path.join(PREVIEW, "showcase-vehicles")
    listed = json.loads(read(os.path.join(out, "renders", "list.json")))
    cards = ""
    for v in listed:
        he, en = VEHICLE_NAMES[v["kind"]]
        if v["paint"] in PAINTS:
            he, en = he + ", " + PAINTS[v["paint"]][0], en + ", " + PAINTS[v["paint"]][1]
        he, en = "%s · %d בסצנה" % (he, v["count"]), "%s · %d in the scene" % (en, v["count"])
        cards += '<figure><img src="renders/%s" alt="" loading="lazy"><figcaption data-he="%s" data-en="%s">%s</figcaption></figure>' % (v["file"], he, en, he)
    total = sum(v["count"] for v in listed)
    page = """<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>הרכבים | כיכר צינה (דיזנגוף) 1938</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700&display=swap">
<style>
  body { margin: 0; padding: 16px 0 32px; background: #ece3cc; color: #2d2016; font: 400 1rem/1.5 "Heebo", "Segoe UI", Arial, sans-serif; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 19rem), 1fr)); gap: 14px; width: min(100% - 2rem, 62rem); margin: 16px auto 0; }
  figure { margin: 0; background: #fbf6e8; border: 1px solid #d8c9a4; border-radius: 12px; overflow: hidden; }
  figure img { display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover; }
  figcaption { padding: 8px 12px 10px; font-weight: 700; }
</style>
""" + STYLE + "</head><body>\n" + VEHICLES + '<div class="grid">' + cards + """</div>
<script>
  if (/[?&]lang=en\\b/.test(location.search)) { document.documentElement.lang = "en"; document.documentElement.dir = "ltr"; document.title = "The vehicles | Zina Square (Dizengoff) 1938";
    document.querySelectorAll("figcaption").forEach((c) => { c.textContent = c.dataset.en; }); }
</script>
</body></html>
"""
    write(os.path.join(out, "index.html"), page)
    sheet = Image.new("RGB", (960, 640))
    first = {}
    for v in listed:
        first.setdefault(v["kind"], v["file"])
    for i, kind in enumerate(("car_bus_city", "car_sedan", "car_truck", "car_cart")):
        sheet.paste(Image.open(os.path.join(out, "renders", first[kind])).resize((480, 320), Image.LANCZOS), ((i % 2) * 480, (i // 2) * 320))
    sheet.save(os.path.join(PREVIEW, "about", "tool_vehicles.webp"), "WEBP", quality=80, method=6)
    print("vehicles:", len(listed), "pictures,", total, "in the scene")


def shops():
    src, out = os.path.join(PREVIEW, "shops"), os.path.join(PREVIEW, "showcase-shops")
    for part in ("renders", "signs"):
        shutil.copytree(os.path.join(src, part), os.path.join(out, part), dirs_exist_ok=True)
    os.makedirs(os.path.join(out, "textures"), exist_ok=True)
    catalog = read(os.path.join(src, "catalog.js"))
    for png in sorted(glob.glob(os.path.join(src, "textures", "*.png"))):
        name = os.path.basename(png)
        Image.open(png).convert("RGB").save(os.path.join(out, "textures", name[:-4] + ".jpg"), quality=84, optimize=True, progressive=True)
        catalog = catalog.replace('"textures/%s"' % name, '"textures/%s.jpg"' % name[:-4])
    assert ".png\"" not in catalog.replace('"file": ', "").split('"texture": ')[-1], "a drawing still points at a PNG"
    write(os.path.join(out, "catalog.js"), catalog)
    shutil.copyfile(os.path.join(src, "signs.js"), os.path.join(out, "signs.js"))
    page = read(os.path.join(src, "index.html"))
    page = rep(page, "<title>חנויות | כיכר דיזנגוף 1939</title>", "<title>החנויות | כיכר צינה (דיזנגוף) 1938</title>")
    page = rep(page, "<strong>כיכר דיזנגוף · 1939</strong>", "<strong>כיכר צינה (דיזנגוף) · 1938</strong>")
    page = rep(page, 'href="../people/index.html">בדיקת דמויות</a>', 'href="../showcase-people/">הדמויות</a>')
    page = rep(page, "</head>", STYLE + "</head>")
    page = rep(page, '<main class="wrap">', SHOPS + '<main class="wrap">')
    write(os.path.join(out, "index.html"), page)


def people():
    src, out = os.path.join(PREVIEW, "people"), os.path.join(PREVIEW, "showcase-people")
    os.makedirs(out, exist_ok=True)
    for name in ("lineup.glb", "lineup.json"):
        shutil.copyfile(os.path.join(src, name), os.path.join(out, name))
    page = read(os.path.join(src, "index.html"))
    assert page.count("<title>") == 1
    head, rest = page.split("<title>")
    page = head + "<title>הדמויות | כיכר צינה (דיזנגוף) 1938" + rest[rest.index("</title>"):]
    page = rep(page, "</head>", STYLE + """<style>
  [data-a="bad"], #marked { display: none; }
  .story { margin-top: 14px; }
</style>
</head>""")
    page = rep(page, "</header>", "</header>\n" + PEOPLE)
    a = page.index("    msg.innerHTML = 'הדף נפתח כקובץ")
    b = page.index("\n", a)
    page = page[:a] + '    msg.textContent = "הדף נפתח כקובץ ולכן הדמויות לא נטענות. לפתוח אותו מהאתר.";' + page[b:]
    page = rep(page, "הקבצים לא נטענו. יש להריץ את בניית המודל ולפתוח דרך השרת המקומי.", "הדמויות לא נטענו. נסו לרענן את הדף.")
    write(os.path.join(out, "index.html"), page)


if __name__ == "__main__":
    shops()
    people()
    vehicles()
    for d in ("showcase-shops", "showcase-people", "showcase-vehicles"):
        files = [p for p in glob.glob(os.path.join(PREVIEW, d, "**"), recursive=True) if os.path.isfile(p)]
        print(d, len(files), "files", round(sum(map(os.path.getsize, files)) / 1e6, 1), "MB")
