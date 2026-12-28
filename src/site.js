(function () {
  "use strict";
  const views = [...document.querySelectorAll(".view")], title = document.title;
  const old = document.body.dataset.old.split(" ");
  // 예전 서류에 적힌 주소가 끊기지 않게 새 자리로 보낸다
  const moved = { "": "home", s0: "home", work: "projects", more: "projects", s5: "studio", s6: "gyeotnun", s10: "aiieum", s13: "about", contact: "about" };
  function place(hash) {
    let h = decodeURIComponent(hash.replace("#", ""));
    if (h === "plans") return "plans.pdf"; // 프로필의 기획서 링크
    h = h in moved ? moved[h] : h.replace(/^pick-/, "");
    let el = document.getElementById(h);
    // #studio-full, #gyeotnun-brief 처럼 나뉘어 있던 화면은 그 프로젝트의 한 페이지로 보낸다
    if (!el || !el.closest(".view")) el = views.find((v) => v.id === h.split("-")[0]);
    return el || (old.includes(h) ? "demo.html#" + h : views[0]);
  }
  function show(el, y) {
    const view = el.closest(".view");
    views.forEach((v) => { v.hidden = v !== view; });
    document.title = view.id === "home" ? title : view.querySelector("h1").firstChild.textContent + " | " + title;
    if (y != null) scrollTo(0, y);
    else if (el === view) scrollTo(0, 0);
    else el.scrollIntoView();
  }
  const keep = () => { try { history.replaceState({ y: scrollY }, ""); } catch (e) { /* 미리보기 */ } };
  function route(y) {
    const el = place(location.hash);
    if (typeof el === "string") location.replace(el); else show(el, y);
  }
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const el = place(a.getAttribute("href"));
    if (typeof el === "string") return;
    e.preventDefault(); keep();
    try { history.pushState(null, "", a.getAttribute("href")); } catch (x) { /* 미리보기 */ }
    show(el);
    const h = el.closest(".view").querySelector("h1"); h.tabIndex = -1; h.focus({ preventScroll: true });
  });
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  let t; addEventListener("scroll", () => { clearTimeout(t); t = setTimeout(keep, 150); }, { passive: true });
  addEventListener("popstate", (e) => route(e.state ? e.state.y : null));
  route(history.state ? history.state.y : null);
})();
