// ---------- background music: a loop under the scene (another one at night), with one button to switch it off ----------
  // The track is blender/preview/audio/ambient.m4a: the first piece of Marek Weber's "In Old Vienna", cut and turned
  // down. Both tracks are published by the owner's decision; rights holders can ask for removal (see "about"). Where the file is
  // missing the button never appears. The music starts with the page; most browsers refuse sound before a touch or
  // a key, and then it begins with the first one. Every new visit starts with it on, and a stop is kept for that
  // tab only. It stops while a film plays in a window, and while the page is out of sight.
  const MUSIC = { artist: "Marek Weber", title: "In Old Vienna",             // whose track it is: shown while it plays and in "about"
    url: "https://www.youtube.com/watch?v=4uK5FI7s7Rg" };
  // Night has a song of its own (audio/night.m4a, cut to begin where the singing does). Where that file is missing
  // the day's music simply goes on into the night.
  const NIGHT_MUSIC = { artist: say("התרנגולים", "The Roosters"), title: say("אין כמו יפו בלילות", "No Place Like Jaffa at Night"),
    url: "https://www.youtube.com/watch?v=UQ8DC7C31Lw", ready: false };
  let musicReady = Promise.resolve(false);      // true once there is a track to play and nobody stopped it
  {
    const TRACK = "../audio/ambient.m4a?v=4",   /* v: raise when the file changes */ NIGHT_TRACK = "../audio/night.m4a?v=1";
    const btn = $("sound-btn"), card = $("card"), credit = $("now-playing");
    const link = document.createElement("a");                // lies over the caption while the night song is named there
    link.className = "song-link"; link.target = "_blank"; link.rel = "noopener"; link.hidden = true;
    link.setAttribute("aria-label", say("לשמיעת המקור ביוטיוב", "Hear the original on YouTube")); link.title = link.getAttribute("aria-label");
    btn.after(link);
    let day = null, night = null, started = false, fade = 0, want = true, dark = false, named = "";
    try { want = sessionStorage.getItem("kikarSound") !== "0"; } catch (e) { /* storage blocked: on */ }
    const filming = () => !!card.querySelector("iframe, .film");
    const fades = (() => { const a = new Audio(); a.volume = .5; return a.volume === .5; })();      // iPhones keep volume at 1
    function name() {                                        // whose track the player names
      const m = dark && night ? NIGHT_MUSIC : MUSIC;
      link.hidden = btn.hidden; link.href = m.url; btn.classList.toggle("linked", !link.hidden);
      if (named === m.title) return;                         // writing it again would restart the running line
      named = m.title; credit.querySelector("b").textContent = m.artist; credit.querySelectorAll("em").forEach((e) => { e.textContent = "\u266A " + m.title; });
    }
    function draw() {
      const on = started && want, label = say(on ? "השתקת המוזיקה" : "הפעלת המוזיקה", on ? "Mute the music" : "Play the music");
      btn.setAttribute("aria-pressed", String(on)); btn.setAttribute("aria-label", label); btn.title = label;
      name();
    }
    function apply() {                                       // what should be heard right now
      if (!day) return;
      clearInterval(fade);
      const both = [day, night].filter(Boolean), now = dark && night ? night : day;
      if (!(started && want) || filming() || document.hidden) { both.forEach((a) => a.pause()); return; }
      if (now.paused) {
        now.volume = fades ? 0 : 1;                          // comes in softly (the files themselves are quiet)
        now.play().then(draw).catch((e) => { if (e && e.name === "AbortError") return; started = false; draw(); });   // not allowed yet: the next touch tries again
      }
      if (!fades) { both.forEach((a) => { if (a !== now) a.pause(); }); return; }
      fade = setInterval(() => {                             // one goes out as the other comes in
        let busy = false;
        both.forEach((a) => {
          if (a !== now && a.paused) return;
          const to = a === now ? 1 : 0;
          if (a.volume !== to) { a.volume = clamp(a.volume + (to ? .05 : -.05), 0, 1); if (Math.abs(a.volume - to) < .01) a.volume = to; busy = true; }
          if (!to && a.volume === 0) a.pause();
        });
        if (!busy) clearInterval(fade);
      }, 110);
    }
    const first = (e) => {
      if (!day || started || !want || (e.target.closest && e.target.closest("#sound-btn"))) return;
      started = true; draw(); apply();
    };
    ["click", "touchend", "keydown"].forEach((n) => addEventListener(n, first, true));
    btn.addEventListener("click", () => {
      want = !(started && want); started = true;
      try { sessionStorage.setItem("kikarSound", want ? "1" : "0"); } catch (e) { /* storage blocked: until a reload */ }
      draw(); apply();
    });
    // day and night (web/night.js marks the page); every night the song starts from its beginning
    new MutationObserver(() => {
      const now = document.body.classList.contains("night");
      if (now === dark) return;
      dark = now; if (dark && night && night.paused) night.currentTime = 0;
      draw(); apply();
    }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
    // a film opened in the window silences the music; closing the window brings it back
    new MutationObserver(apply).observe(card, { childList: true, subtree: true });
    document.addEventListener("visibilitychange", apply);
    const player = (src) => { const a = new Audio(); a.preload = "none"; a.loop = true; a.src = src; return a; };
    const there = (src) => fetch(src, { method: "HEAD" }).then((r) => r.ok).catch(() => false);   // offline: no music
    musicReady = there(TRACK).then((ok) => {
      if (!ok) return false;
      day = player(TRACK);
      btn.hidden = false; draw();
      if (want) { started = true; apply(); }                 // at once, where the browser allows it
      there(NIGHT_TRACK).then((got) => { if (!got) return; night = player(NIGHT_TRACK); NIGHT_MUSIC.ready = true; draw(); apply(); });
      return want;
    });
  }
  // The door: browsers allow sound only after a press, so with music the loading veil waits for one (load.js).
  // The press itself starts the music, like any first touch. Not after a change of language, and not with ?nointro.
  async function atTheDoor() {
    if (INTRO.quiet || /[?&]nointro\b/.test(location.search) || !(await musicReady)) return;
    const go = $("load-go");
    $("load-bar").parentNode.hidden = true; $("load-text").parentNode.hidden = true; go.hidden = false;
    await new Promise((ok) => go.addEventListener("click", ok, { once: true }));
  }
