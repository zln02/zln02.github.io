"use strict";
(() => {
  for (const group of document.querySelectorAll("[data-album]")) {
    const options = Array.from(group.querySelectorAll("[data-choice]"));
    const save = group.querySelector(".download");
    function choose(choice) {
      for (const option of options) {
        const active = option === choice;
        const panel = document.getElementById(option.getAttribute("aria-controls"));
        option.setAttribute("aria-pressed", String(active));
        if (!active) panel.querySelector("video").pause();
        panel.hidden = !active;
      }
      const video = document.getElementById("v-" + choice.dataset.choice);
      save.setAttribute("href", video.getAttribute("src"));
      save.setAttribute("aria-label", choice.textContent + " MP4 내려받기");
    }
    for (const option of options) option.addEventListener("click", () => choose(option));
    choose(options[0]);
    group.querySelector(".switch").hidden = false;
  }
  for (const button of document.querySelectorAll("[data-start]")) {
    const video = document.getElementById("v-" + button.dataset.start);
    const showControls = () => {
      button.hidden = true;
      video.controls = true;
    };
    video.controls = false;
    button.hidden = false;
    button.addEventListener("click", async () => {
      showControls();
      video.focus({ preventScroll: true });
      try { await video.play(); }
      catch { button.hidden = false; }
    });
    video.addEventListener("play", showControls);
    const resetPlayer = () => {
      video.controls = false;
      button.hidden = false;
      video.currentTime = 0;
      if (document.activeElement === video) button.focus({ preventScroll: true });
    };
    video.addEventListener("ended", resetPlayer);
    video.addEventListener("pause", () => {
      if (video.closest("[hidden]")) resetPlayer();
    });
  }
})();
