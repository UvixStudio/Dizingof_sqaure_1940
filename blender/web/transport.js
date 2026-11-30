// ---------- point of interest: the city's buses, HaMaavir, Egged and Dan ----------
  // Facts checked on 30.11.2026: HaMaavir joined Galei Aviv in 1928 to form Galei HaMaavir, and Dan was founded on
  // 1.12.1945 from Galei HaMaavir and Ihud Regev (Hamichlol, "Dan"). HaMaavir tested a Leyland double-decker from
  // Aliya Street along Allenby (JTA, 11.12.1936). Egged was founded on 1.1.1933 from four cooperatives, mostly for
  // the roads between the towns (Hebrew Wikipedia). The pictures are in preview/transport/; their sources are not
  // known yet, and the card says so.
  {
    const p = (t) => `<p>${esc(t)}</p>`, h = (t) => `<h3>${esc(t)}</h3>`;
    const commons = (name) => `https://commons.wikimedia.org/wiki/Special:FilePath/${encodeURIComponent(name).replace(/'/g, "%27")}?width=960`;
    const shot = (file, he, en) => ({ file, he, en });
    const own = (file, he, en) => ({ file: file + ".jpg", he, en });
    const BUSES = [
      shot(commons("Palestine disturbances 1936. An exhibit at the Fair 'a double decker' motor bus (Tel Aviv) LOC matpc.18132.jpg"),
        "אוטובוס דו־קומתי ביריד בתל אביב, 1936. אוסף מטסון, ספריית הקונגרס, ויקישיתוף, נחלת הכלל.", "A double-decker at the Tel Aviv fair, 1936. Matson Collection, Library of Congress, Wikimedia Commons, public domain."),
      own("doubledecker", "אוטובוס דו־קומתי חולף על פני קולנוע מוגרבי, 1939. מקור: PastVu.", "A double-decker passing the Mugrabi cinema, 1939. Source: PastVu."),
      shot(commons("110277 tel aviv - magen david square PikiWiki Israel.png"),
        "כיכר מגן דוד, שנות ה־30. ישראל פרקר, פיקיוויקי, ויקישיתוף, נחלת הכלל.", "Magen David Square, 1930s. Israel Preker, PikiWiki, Wikimedia Commons, public domain."),
      shot(commons("MUGRABI SQUARE IN TEL AVIV. כיכר מוגרבי בתל אביב.D24-097.jpg"),
        "כיכר מוגרבי, 1934. צילום: זולטן קלוגר, לשכת העיתונות הממשלתית, ויקישיתוף, נחלת הכלל.", "Mugrabi Square, 1934. Photo: Zoltan Kluger, Government Press Office, Wikimedia Commons, public domain."),
      own("driver_line4", "נהג אוטובוס של המעביר, תל אביב, 1936. צילום: רודי ויסנשטיין, הצלמניה.", "A HaMaavir bus driver, Tel Aviv, 1936. Photo: Rudi Weissenstein, The PhotoHouse."),
      own("egged_station", "תחנת אגד בתל אביב, 1938. מקור: הצלמניה.", "An Egged station in Tel Aviv, 1938. Source: The PhotoHouse."),
      own("station_sea", "חניית אוטובוסים ברחוב היורד אל הים.", "Buses parked on a street running down to the sea."),
      own("old_green_bus", "פורד פרגו, \"טפלה\", דגם 1942, בצבעי דרום יהודה. צילום: Egged02, פליקר, 2011.", "A 1942 Ford Fargo in the colours of Drom Yehuda. Photo: Egged02, Flickr, 2011.")
    ];
    const TICKETS = [
      shot(commons("A BUS TICKET VENDOR IN TEL AVIV. מוכרת כרטיסי אוטובוס בתל אביב.D24-043.jpg"),
        "מכירת כרטיסי אוטובוס בתל אביב, 1936. צילום: זולטן קלוגר, לשכת העיתונות הממשלתית, ויקישיתוף, נחלת הכלל.", "Selling bus tickets in Tel Aviv, 1936. Photo: Zoltan Kluger, Government Press Office, Wikimedia Commons, public domain."),
      own("ticket_6mils", "כרטיס נסיעה של המעביר, 6 מיל.", "A HaMaavir ride ticket, 6 mils."),
      own("ticket_60mils", "כרטיסייה של המעביר, 60 מיל.", "A HaMaavir multi-ride card, 60 mils."),
      own("monthly_pass", "כרטיס מנוי: המעביר, אגודה שתופית.", "A season pass: HaMaavir, cooperative society.")
    ];
    CARDS.transport = {
      title: say("האוטובוסים של תל אביב", "The buses of Tel Aviv"), by: say("המעביר, אגד ודן", "HaMaavir, Egged and Dan"), sub: say("1928 עד 1945", "1928 to 1945"),
      body: [], buses: BUSES, tickets: TICKETS,
      extra: `<div class="slides" id="bus-slides" hidden></div>`
        + h(say("המעביר", "HaMaavir"))
        + p(say("המעביר היה קואופרטיב האוטובוסים העירוניים של תל אביב. ב־1928 התאחדו המעביר וגלי אביב לארגון אחד, גלי המעביר.",
          "HaMaavir was Tel Aviv's city bus cooperative. In 1928 HaMaavir and Galei Aviv joined into one, Galei HaMaavir."))
        + p(say("בדצמבר 1936 בחנה המעביר אוטובוס דו־קומתי מתוצרת ליילנד, כדי להקל על העומס ברחובות. המסלול: מרחוב העליה, דרך אלנבי וכיכר הרברט סמואל, אל רחוב ארלוזורוב.",
          "In December 1936 HaMaavir tried a Leyland double-decker to ease the crowded streets: from Aliya Street, along Allenby and Herbert Samuel Square, to Arlosoroff Street."))
        + h(say("כרטיסים", "Tickets"))
        + p(say("על הכרטיסים נכתב: שרות אוטובוסים ציבורי בתל אביב. המחיר צוין במילים, המטבע של אותם ימים.", "The tickets read: public bus service in Tel Aviv. Prices were in mils, the money of the time."))
        + `<div class="slides" id="ticket-slides" hidden></div>`
        + h(say("אגד", "Egged"))
        + p(say("אגד נוסדה ב־1 בינואר 1933 מאיחוד של ארבעה קואופרטיבים, ואת שמה הציע חיים נחמן ביאליק. עיקר הקווים שלה היו בין הערים, ובהן ירושלים, תל אביב וחיפה.",
          "Egged was founded on 1 January 1933 from four cooperatives, and Haim Nahman Bialik suggested its name. Its lines ran mostly between the towns, among them Jerusalem, Tel Aviv and Haifa."))
        + h(say("דן", "Dan"))
        + p(say("ב־1 בדצמבר 1945 התאחדו גלי המעביר ואיחוד רגב לקואופרטיב חדש בשם דן.",
          "On 1 December 1945 Galei HaMaavir and Ihud Regev merged into a new cooperative, Dan.")),
      credit: say("מקורות: ויקיפדיה העברית (אגד), המכלול (דן), סוכנות הידיעות היהודית, 11.12.1936. מקורות התצלומים מופיעים לידם.",
        "Sources: Hebrew Wikipedia (Egged), Hamichlol (Dan), Jewish Telegraphic Agency, 11.12.1936. Picture sources are named beside them."),
      links: [
        { t: say("הצלמניה: נהג המעביר", "The PhotoHouse: HaMaavir driver"), u: "https://www.thephotohouse.co.il/products/prt-b3-16-rec-p" },
        { t: say("הצלמניה: תחנת אגד", "The PhotoHouse: Egged station"), u: "https://www.thephotohouse.co.il/products/prt-2156-rec-l" },
        { t: say("פליקר: הפורד הירוק", "Flickr: the green Ford"), u: "https://www.flickr.com/photos/egged02/6210021773/" },
        { t: say("PastVu: הדו־קומתי ליד מוגרבי", "PastVu: the double-decker at Mugrabi"), u: "https://pastvu.com/p/1705637" },
        { t: say("ויקיפדיה: אגד", "Hebrew Wikipedia: Egged"), u: "https://he.wikipedia.org/wiki/%D7%90%D7%92%D7%93" },
        { t: say("המכלול: דן", "Hamichlol: Dan"), u: "https://www.hamichlol.org.il/%D7%97%D7%91%D7%A8%D7%AA_%D7%93%D7%9F" },
        { t: say("הידיעה מ־1936 על הדו־קומתי", "The 1936 report on the double-decker"), u: "https://www.jta.org/archive/double-deck-bus-tested-in-tel-aviv" }
      ]
    };
  }
  // the two sliders wake up when the card is drawn (refSlides, web/about.js)
  new MutationObserver(() => {
    [["bus-slides", "buses"], ["ticket-slides", "tickets"]].forEach(([id, list]) => {
      const box = document.getElementById(id);
      if (box && !box.dataset.on) { box.dataset.on = "1"; refSlides(box, CARDS.transport[list], "../transport/"); }
    });
  }).observe(document.getElementById("card"), { childList: true, subtree: true });
  // at the edge of the walk, where the buses go round the square
  addHotspot("transport", "person", P(33, D(245), 3.0), P(23.5, D(240), 1.75), P(41, D(251), 2.2));
  hotspots[hotspots.length - 1].aside = true;
