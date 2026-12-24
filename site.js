(function () {
  "use strict";
  const views = [...document.querySelectorAll(".view")], title = document.title;
  // 예전 서류에 적힌 주소가 끊기지 않게 새 자리로 보낸다
  const moved = { s6: "gyeotnun", s10: "aiieum", s5: "studio", work: "projects", s13: "contact", s0: "home" };

  function show(id, to, smooth) {
    views.forEach((v) => { v.hidden = v.id !== id; });
    document.body.dataset.at = id;
    const h = document.querySelector(`#${id} h1`);
    document.title = id === "home" ? title : `${h.textContent} | zln02`;
    const el = to && document.getElementById(to);
    if (el) el.scrollIntoView({ behavior: smooth ? "smooth" : "instant", block: "start" });
    else scrollTo({ top: 0, behavior: "instant" });
  }
  function route() {
    let h = location.hash.slice(1);
    h = moved[h] || h;
    if (!h) return show("home");
    const el = document.getElementById(h), v = el && el.closest(".view");
    if (v) show(v.id, el === v ? "" : h);
    else location.replace("demo.html#" + h); // 여기 없는 자리는 예전 시연 모음에 있다
  }
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const h = a.getAttribute("href").slice(1), el = document.getElementById(h), v = el && el.closest(".view");
    if (!v) return;
    e.preventDefault();
    const same = !v.hidden;
    try { history.pushState(null, "", "#" + h); } catch (x) { /* 미리보기에서는 주소를 바꾸지 못한다 */ }
    show(v.id, el === v ? "" : h, same);
    if (!same) { const t = v.querySelector("h1"); t.tabIndex = -1; t.focus({ preventScroll: true }); }
  });
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  addEventListener("popstate", route);
  route();
  addEventListener("load", () => requestAnimationFrame(route)); // 브라우저가 주소의 자리로 먼저 내려간 것을 되돌린다
  // 지금 읽는 부분을 위쪽 순서 줄에 표시하고, 좁은 화면에서는 보이는 자리로 옮긴다
  const seen = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    const link = document.querySelector(`.toc a[href="#${e.target.id}"]`), nav = link.parentNode;
    nav.querySelectorAll("a").forEach((a) => { if (a === link) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    nav.scrollTo({ left: link.offsetLeft - nav.offsetLeft - 24, behavior: "smooth" });
  }), { rootMargin: "-20% 0px -70% 0px" });
  document.querySelectorAll(".story section[id]").forEach((s) => seen.observe(s));
})();
