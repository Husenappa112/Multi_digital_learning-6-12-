/** Interactive Lesson Video Player, Reader Font Controls, and Live API Explorer */

const SPEECH_LANG_MAP = {
  en: "en-IN",
  kn: "kn-IN",
  hi: "hi-IN",
  ta: "ta-IN",
  te: "te-IN",
  mr: "mr-IN",
  bn: "bn-IN",
  ml: "ml-IN",
  gu: "gu-IN",
  or: "or-IN",
  pa: "pa-IN",
  ur: "ur-PK",
};

document.addEventListener("DOMContentLoaded", () => {
  // Interactive slide-based educational video lesson players
  document.querySelectorAll("[data-video-player]").forEach((player) => {
    const slides = JSON.parse(player.dataset.slides || "[]");
    const langCode = player.dataset.langCode || "en";
    if (!slides.length) return;

    let idx = 0;
    const titleEl = player.querySelector(".slide-heading");
    const bulletsEl = player.querySelector(".slide-bullets");
    const formulaEl = player.querySelector(".slide-formula");
    const counterEl = player.querySelector(".slide-counter");
    const prevBtn = player.querySelector(".btn-prev-slide");
    const nextBtn = player.querySelector(".btn-next-slide");
    const speakBtn = player.querySelector(".btn-speak-slide");

    const render = () => {
      const s = slides[idx];
      titleEl.textContent = s.heading || "";
      bulletsEl.innerHTML = "";
      (s.bullets || []).forEach((b) => {
        const li = document.createElement("li");
        li.textContent = b;
        bulletsEl.appendChild(li);
      });
      if (s.formula) {
        formulaEl.style.display = "block";
        formulaEl.textContent = s.formula;
      } else {
        formulaEl.style.display = "none";
      }
      counterEl.textContent = `Slide ${idx + 1} / ${slides.length}`;
    };

    prevBtn?.addEventListener("click", () => {
      idx = (idx - 1 + slides.length) % slides.length;
      render();
    });

    nextBtn?.addEventListener("click", () => {
      idx = (idx + 1) % slides.length;
      render();
    });

    speakBtn?.addEventListener("click", () => {
      if (!("speechSynthesis" in window)) {
        alert("Speech narration is not supported in this browser.");
        return;
      }
      window.speechSynthesis.cancel();
      const s = slides[idx];
      const text = s.narration || `${s.heading}. ${(s.bullets || []).join(". ")}`;
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = SPEECH_LANG_MAP[langCode] || "en-IN";
      window.speechSynthesis.speak(utter);
    });

    render();
  });

  // Reader font size adjuster
  const readerPaper = document.getElementById("reader-paper");
  if (readerPaper) {
    let fontSize = 16.5;
    document.getElementById("font-inc")?.addEventListener("click", () => {
      fontSize = Math.min(26, fontSize + 1.5);
      readerPaper.style.fontSize = `${fontSize}px`;
    });
    document.getElementById("font-dec")?.addEventListener("click", () => {
      fontSize = Math.max(13, fontSize - 1.5);
      readerPaper.style.fontSize = `${fontSize}px`;
    });
  }

  // Live API Explorer on /api-docs
  document.querySelectorAll("[data-api-try]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const endpoint = btn.dataset.apiTry;
      const out = document.getElementById("api-live-output");
      if (!out) return;
      out.textContent = `Fetching ${endpoint} ...`;
      try {
        const res = await fetch(endpoint);
        const data = await res.json();
        out.textContent = JSON.stringify(data, null, 2);
      } catch (err) {
        out.textContent = `Error: ${err.message}`;
      }
    });
  });
});
