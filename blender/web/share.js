  // ---------- sharing the square: from the round button and from the end of "about" ----------
  const SHARE = LANG_EN ? { title: "Zina Square (Dizengoff) 1940", text: "You've walked past Dizengoff Square a thousand times. Never seen it like this.\nBack to 1940: a fountain, white Bauhaus houses and a cinema. Sound on, turn your phone, and you're standing in the middle of the square." }
    : { title: "כיכר צינה (דיזנגוף) 1940", text: "עברתם בדיזנגוף אלף פעם. ככה עוד לא ראיתם אותה.\nחוזרים ל־1940: מזרקה, בתי באוהאוס לבנים וקולנוע. מדליקים סאונד, מזיזים את הטלפון, ואתם עומדים באמצע הכיכר." };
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
