(function () {
  "use strict";
  const views = [...document.querySelectorAll(".view")], title = document.title;
  document.querySelectorAll("[data-print]").forEach((button) => button.addEventListener("click", () => window.print()));
  // 예전 서류에 적힌 주소가 끊기지 않게 새 자리로 보낸다
  const moved = { "pick-flu": "flu", more: "projects", s6: "gyeotnun", s10: "aiieum", s5: "studio", work: "projects", s13: "contact", s0: "home" };

  function show(id, to, smooth) {
    views.forEach((v) => { v.hidden = v.id !== id; });
    document.body.dataset.at = id;
    const h = document.querySelector(`#${id} h1`), nm = document.querySelector(`#${id}.sheet .nm`);
    document.title = id === "home" ? title : `${nm ? nm.textContent.split(" · ")[0] + " " : ""}${h.textContent} | zln02`;
    const el = to && document.getElementById(to);
    if (el) el.scrollIntoView({ behavior: smooth && !matchMedia("(prefers-reduced-motion: reduce)").matches ? "smooth" : "instant", block: "start" });
    else scrollTo({ top: 0, behavior: "instant" });
  }
  const lost = document.querySelector(".lost"), old = document.body.dataset.old.split(" ");
  function route(y) {
    let h = location.hash.slice(1);
    h = moved[h] || h;
    lost.hidden = true;
    const el = h && document.getElementById(h), v = el && el.closest(".view");
    if (v) show(v.id, el === v ? "" : h);
    else if (old.includes(h)) return location.replace("demo.html#" + h); // 예전 시연 모음에 있는 자리
    else {
      // 모르는 주소는 가장 가까운 이야기나 첫 화면을 열고, 왜 여기인지 알려 준다
      const near = views.find((x) => x.id === h.split("-")[0]);
      show(near ? near.id : "home");
      lost.hidden = !h;
    }
    if (y) scrollTo({ top: y, behavior: "instant" });
  }
  // 뒤로 갔을 때 읽던 자리로 돌아오도록 자리를 기억한다
  const keep = () => { try { history.replaceState({ y: Math.round(scrollY) }, ""); } catch (x) { /* 미리보기 */ } };
  const kept = () => (history.state && history.state.y) || 0;
  let rest = 0;
  addEventListener("scroll", () => { clearTimeout(rest); rest = setTimeout(keep, 200); }, { passive: true });
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const h = a.getAttribute("href").slice(1), el = document.getElementById(h), v = el && el.closest(".view");
    if (!v) return;
    e.preventDefault();
    const same = !v.hidden;
    clearTimeout(rest); keep(); lost.hidden = true;
    try { history.pushState(null, "", "#" + h); } catch (x) { /* 미리보기에서는 주소를 바꾸지 못한다 */ }
    show(v.id, el === v ? "" : h, same);
    if (!same) { const t = v.querySelector("h1"); t.tabIndex = -1; t.focus({ preventScroll: true }); }
  });
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  addEventListener("popstate", () => { clearTimeout(rest); route(kept()); });
  const first = kept();
  let touched = false; // 다 불러오기 전에 이미 읽기 시작했으면 자리를 옮기지 않는다
  ["wheel", "touchmove", "keydown", "pointerdown"].forEach((t) => addEventListener(t, () => { touched = true; }, { once: true, passive: true }));
  route(first);
  addEventListener("load", () => requestAnimationFrame(() => { if (!touched) route(first); })); // 브라우저가 주소의 자리로 먼저 내려간 것을 되돌린다
  // 지금 읽는 부분을 위쪽 순서 줄에 표시하고, 좁은 화면에서는 보이는 자리로 옮긴다
  const seen = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    const link = document.querySelector(`.story .toc a[href="#${e.target.id}"]`);
    if (!link) return;
    const nav = link.parentNode;
    nav.querySelectorAll("a").forEach((a) => { if (a === link) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    nav.scrollTo({ left: link.offsetLeft - nav.offsetLeft - 24, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
  }), { rootMargin: "-20% 0px -70% 0px" });
  document.querySelectorAll(".story section[id]").forEach((s) => seen.observe(s));
  // 좁은 화면에서 지금 보는 자료의 이름이 줄 안에 보이게 한다
  const tab = () => document.querySelectorAll(".sheet:not([hidden]) .tabs").forEach((n) => { const a = n.querySelector("[aria-current]"); n.scrollLeft = a.offsetLeft - n.offsetLeft - 24; });
  addEventListener("hashchange", tab); addEventListener("load", () => setTimeout(tab, 50));
  document.addEventListener("click", () => setTimeout(tab, 0));

  // 움직임. 화면에 들어오면 한 번 재생하고 멈춘다. 움직임을 줄이도록 설정한 사람에게는 단추를 눌렀을 때만 보여 준다
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!calm) document.documentElement.classList.add("mo");
  const label = (b, on) => { b.textContent = on ? "멈추기" : b.dataset.seen ? "다시 보기" : b.dataset.name; };

  // 영상과 그림 하나를 같은 방법으로 다룬다: play, stop, at(지금 초)
  function player(box) {
    const video = box.querySelector("video"), sim = box.querySelector(".sim"), steps = [...box.querySelectorAll("li")], button = box.querySelector(".play");
    let raf = 0, t0 = 0;
    const mark = (t) => steps.forEach((s, i) => s.classList.toggle("now", t >= +s.dataset.t && (i === steps.length - 1 || t < +steps[i + 1].dataset.t)));
    const draw = (t) => {
      const len = +sim.dataset.len, x = 40 + Math.min(t / len, 1) * 940, line = sim.querySelector(".co");
      sim.querySelector("clipPath rect").setAttribute("width", x);
      const p = line.points, dot = sim.querySelector(".dot");
      for (let i = 1; i < p.numberOfItems; i++) { const a = p.getItem(i - 1), b = p.getItem(i); if (x <= b.x || i === p.numberOfItems - 1) { dot.setAttribute("cx", x); dot.setAttribute("cy", a.y + (b.y - a.y) * Math.min(1, (x - a.x) / (b.x - a.x))); break; } }
      sim.classList.toggle("al", t >= 2.4); sim.classList.toggle("ac", t >= 5.4 && t < 8.6);
    };
    const end = () => { cancelAnimationFrame(raf); button.dataset.seen = 1; box.classList.remove("run"); label(button, false); };
    const tick = () => {
      const t = video ? video.currentTime : (performance.now() - t0) / 1000;
      mark(t); if (sim) draw(t);
      if (sim ? t >= +sim.dataset.len : video.ended) return end();
      raf = requestAnimationFrame(tick);
    };
    const api = {
      play() {
        cancelAnimationFrame(raf); box.classList.add("run"); label(button, true);
        if (video) { if (video.ended || button.dataset.seen) video.currentTime = 0; video.play().catch(end); } else t0 = performance.now();
        tick();
      },
      stop() { if (video) video.pause(); end(); },
      get on() { return box.classList.contains("run"); },
    };
    return api;
  }
  // 아키텍처: 자료가 지나가는 순서대로 칸과 화살표를 짚는다
  function flow(section) {
    const button = section.querySelector(".play"), arch = section.querySelector(".arch");
    const zones = [...arch.querySelectorAll(".zone")], gaps = [...arch.querySelectorAll(".go")];
    // "0.1" 은 첫 칸의 둘째 상자, "+" 는 화살표로 가기, "-" 는 돌아오기. 글자 수가 몇째 화살표인지다
    const stops = arch.dataset.order.split(" ").map((o) => (/^[+-]/.test(o) ? { el: gaps[o.length - 1], how: o[0] === "+" ? "hot" : "hot back", ms: 950 } : { el: zones[+o.split(".")[0]].querySelectorAll("ul>li")[+o.split(".")[1]], how: "hot", ms: 620 }));
    let timer = 0;
    const off = () => stops.forEach((s) => s.el.classList.remove("hot", "back"));
    const clear = () => { clearTimeout(timer); off(); section.classList.remove("run"); };
    return {
      play() {
        clear(); section.classList.add("run"); label(button, true);
        const step = (i) => { off(); if (i >= stops.length) return this.stop(); stops[i].el.classList.add(...stops[i].how.split(" ")); timer = setTimeout(step, stops[i].ms, i + 1); };
        step(0);
      },
      stop() { clear(); button.dataset.seen = 1; label(button, false); },
      get on() { return section.classList.contains("run"); },
    };
  }
  document.querySelectorAll(".play").forEach((b) => { b.dataset.name = b.textContent; });
  const movers = new Map();
  document.querySelectorAll(".clip").forEach((b) => movers.set(b, player(b)));
  document.querySelectorAll(".sheet .ah").forEach((h) => movers.set(h.parentNode, flow(h.parentNode)));
  movers.forEach((m, box) => box.querySelector(".play").addEventListener("click", () => (m.on ? m.stop() : m.play())));
  const watch = new IntersectionObserver((es) => es.forEach((e) => {
    const m = movers.get(e.target), seen = e.target.querySelector(".play").dataset.seen;
    if (e.isIntersecting && !calm && !seen && !m.on) m.play();
    else if (!e.isIntersecting && m.on) m.stop();
  }), { threshold: 0.45 });
  movers.forEach((m, box) => watch.observe(box));
  // 그래프는 처음 보일 때 한 번 그려진다
  const once = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("on"); once.unobserve(e.target); } }), { rootMargin: "0px 0px -18% 0px" });
  document.querySelectorAll(".fig, .fc, .cv, .steps, .flow").forEach((f) => once.observe(f));
})();
