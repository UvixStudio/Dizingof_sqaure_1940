  // ---------- sharing the square: from the round button and from the end of "about" ----------
  const SHARE = LANG_EN ? { title: "Zina Dizengoff Square 1938", text: "You've walked past Dizengoff Square a thousand times. Never seen it like this.\nAn immersive 3D reconstruction that drops you into the middle of Zina Dizengoff Square in 1938: the fountain, the white Bauhaus houses and the people of the time.\nWalk around the square and switch cameras: from inside it, from the pavement, from a roof, from above and even from behind a car.\nPoints of interest wait inside: who designed the square, how it changed shape over the years, and the cinema and culture that grew around it. The rest is yours to discover.\nTurn the sound on, move your phone, and you're there." }
    : { title: "כיכר צינה דיזנגוף 1938", text: "עברתם בדיזנגוף אלף פעם. ככה עוד לא ראיתם אותה.\nשחזור תלת־ממדי חווייתי שזורק אתכם לאמצע כיכר צינה של 1938: המזרקה, בתי הבאוהאוס הלבנים והאנשים של אז.\nמסתובבים בכיכר ומחליפים מצלמות: מתוך הכיכר, מהמדרכה, מהגג, במבט על ואפילו מאחורי מכונית.\nבפנים מחכות נקודות עניין: מי תכננה את הכיכר, איך שינתה צורה לאורך השנים, ואיזה קולנוע ותרבות צמחו סביבה. את השאר תגלו לבד.\nמדליקים סאונד, מזיזים את הטלפון, ואתם שם." };
  const SHARE_URL = "https://dizingof-sqaure-1940.vercel.app/";   // always the public address, also from a copy running at home
  function copyText(text) {                                  // the clipboard API needs https or localhost
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    const t = document.createElement("textarea"); t.value = text; t.style.cssText = "position:fixed;opacity:0";
    document.body.appendChild(t); t.select();
    const ok = document.execCommand("copy"); t.remove();
    return ok ? Promise.resolve() : Promise.reject(new Error("copy"));
  }
  function share(button) {
    const url = SHARE_URL + (LANG_EN ? "?lang=en" : "");
    // the bar, with its hint, is out of sight while a card is open: then the pressed button says it
    const say = (text) => { if (button) button.textContent = text; else { hintEl.textContent = text; showHint(); } };
    const copy = () => copyText(SHARE.text + "\n" + url).then(() => say("הקישור הועתק"), () => say("העתיקו את הקישור משורת הכתובת"));
    if (!navigator.share) return copy();
    navigator.share({ title: SHARE.title, text: SHARE.text, url }).catch((e) => { if (e.name !== "AbortError") copy(); });
  }
  $("quick-share").addEventListener("click", () => share());
