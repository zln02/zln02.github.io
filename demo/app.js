"use strict";
const all = (q) => Array.from(document.querySelectorAll(q));
const get = (id) => document.getElementById(id);
const items = get("items");
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const noMotion = () => document.documentElement.classList.contains("still") || reduced.matches;
const stopPlayers = (except = null) =>
  all("video").forEach((v) => {
    if (v !== except && !v.paused) v.pause();
  });
all("video").forEach((v) => v.addEventListener("play", () => stopPlayers(v)));
document.addEventListener("visibilitychange", () => {
  if (document.hidden) stopPlayers();
});
const moveTo = (node) => node.scrollIntoView({ block: "start", behavior: "instant" });
const earlier = {
  lab: ["AI Workflow Lab", "AI-Workflow-Lab"],
  s1: ["Urban Immune", "urban-immune-system"],
  s2: ["ThinQ Sentinel", "thinq-workspace-sentinel"],
  quant: ["Quant Agent", null],
};
function showRecord(key) {
  const notice = get("earlier"),
    entry = Object.hasOwn(earlier, key) ? earlier[key] : null;
  notice.hidden = !entry;
  if (!entry) return false;
  notice.replaceChildren(
    document.createTextNode(
      entry[0] +
        (entry[1] ? "의 이전 작업 기록입니다. " : "는 운영을 마쳤으며 소스는 비공개입니다. "),
    ),
  );
  const link = document.createElement("a");
  link.href = entry[1] ? "https://github.com/zln02/" + entry[1] : "#work";
  link.textContent = entry[1] ? "GitHub 기록 보기 ↗" : "현재 대표 작업 보기 ↓";
  notice.append(link);
  notice.focus({ preventScroll: true });
  moveTo(notice);
  return true;
}

const cases = all(".case");
function reveal(hash, focus = true) {
  const key = hash.slice(1);
  const target = get(key);
  const shown = target?.closest(".case");
  const changed = cases.some((panel) => !panel.hidden && panel !== shown);
  cases.forEach((panel) => {
    panel.hidden = panel !== shown;
  });
  if (changed) stopPlayers();
  get("casebook").classList.toggle("active", Boolean(shown));
  if (showRecord(key)) return;
  if (!focus) return;
  const node = target || get("s0");
  if (!node.hasAttribute("tabindex") && !node.matches("a,button,input"))
    node.setAttribute("tabindex", "-1");
  node.focus({ preventScroll: true });
  moveTo(node);
}
window.addEventListener("hashchange", () => reveal(location.hash));
all('a[href^="#"]').forEach((a) =>
  a.addEventListener("click", (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || !get(a.hash.slice(1))) return;
    e.preventDefault();
    if (location.hash !== a.hash) history.pushState(null, "", a.hash);
    reveal(a.hash);
  }),
);
function pressed(selector, active) {
  all(selector).forEach((b) => b.setAttribute("aria-pressed", String(b === active)));
}
document.querySelector(".toggle").hidden = false;
all("[data-layout]").forEach((b) =>
  b.addEventListener("click", () => {
    pressed("[data-layout]", b);
    items.classList.toggle("list", b.dataset.layout === "list");
  }),
);
all("[data-v]").forEach((b) =>
  b.addEventListener("click", () => {
    const video = document.querySelector(".examples video");
    if (b.getAttribute("aria-pressed") === "true") return;
    pressed("[data-v]", b);
    video.pause();
    video.poster = b.dataset.v + "_poster.jpg";
    video.src = b.dataset.v + ".mp4";
    video.setAttribute("aria-label", b.textContent + " 시연");
    video.load();
  }),
);
// Only the five score counts from the public synthetic survey are needed here.
function setUpReport() {
  const counts = get("bars").dataset.counts.split(",").map(Number);
  const total = counts.reduce((sum, n, i) => sum + n * (i + 1), 0);
  const count = counts.reduce((a, b) => a + b, 0);
  const chart = (total / count).toFixed(2),
    headline = (total / count).toFixed(1);
  counts.forEach((n, i) => {
    const row = document.createElement("div");
    row.className = "bin";
    const bar = document.createElement("i");
    bar.style.setProperty("--fill", (n / Math.max(...counts)) * 100 + "%");
    const label = document.createElement("span");
    label.textContent = n + "건";
    row.append(i + 1 + "점", bar, label);
    get("bars").prepend(row);
  });
  const controls = document.querySelector(".checks");
  controls.hidden = false;
  const gv = get("gv"),
    tv = get("tv"),
    status = get("verdict");
  const read = (input) => {
    const value = input.value.trim().replace(",", ".");
    return /^\d+(\.\d{1,3})?$/.test(value) ? Number(value) : NaN;
  };
  function validate() {
    const graph = read(gv),
      text = read(tv);
    const badGraph = graph !== Number(chart),
      badText = text !== Number(headline);
    for (const [input, bad] of [
      [gv, badGraph],
      [tv, badText],
    ]) {
      input.classList.toggle("bad", bad);
      input.setAttribute("aria-invalid", String(bad));
    }
    status.classList.toggle("bad", badGraph || badText);
    const errors = [];
    if (badGraph) errors.push("그래프 데이터는 " + chart + "점");
    if (badText) errors.push("요약은 " + headline + "점");
    status.textContent = errors.length
      ? "불일치 · " + errors.join(", ") + "이 맞습니다."
      : "일치 · 두 값 모두 안전 항목의 평균과 맞습니다.";
    if (!Number.isFinite(graph) || !Number.isFinite(text))
      status.textContent = "두 칸에 모두 숫자를 입력하세요.";
  }
  for (const input of [gv, tv]) {
    input.readOnly = false;
    input.addEventListener("input", () => {
      pressed("[data-fault]", null);
      validate();
    });
  }
  all("[data-fault]").forEach((btn) =>
    btn.addEventListener("click", () => {
      pressed("[data-fault]", btn);
      gv.value = btn.dataset.fault === "graph" ? "4.2" : chart;
      tv.value = btn.dataset.fault === "text" ? "4.2" : headline;
      validate();
    }),
  );
  validate();
}
setUpReport();
async function startReplay() {
  const local = document.getElementById("offline-replay");
  const replay = async () => {
    if (location.protocol === "file:" && local) return JSON.parse(local.textContent);
    const response = await fetch("demo/quality-replay.json");
    if (!response.ok) throw new Error("replay unavailable");
    return response.json();
  };
  const { policy, scenarios } = await replay();
  const controls = all("[data-case]"),
    slider = get("run-step"),
    rows = all(".run-stats>div");
  const names = {
    warming: "표본 부족",
    ok: "경고 없음",
    alert: "경고 발생",
    holding: "경고 유지",
    recovered: "경고 해제",
  };
  const cases = new Map(scenarios.map((s) => [s.id, s.steps]));
  if (!controls.every((b) => cases.get(b.dataset.case)?.length)) return;
  let key, steps;
  function explain({ global: g, worker, fallback }, n) {
    if (g.state === "warming")
      return (
        "이번 요청은 " +
        worker +
        "에서 " +
        (fallback ? "기본" : "AI") +
        " 질문으로 응답했습니다. 전체 요청이 " +
        policy.minimum +
        "건 쌓일 때까지 판단을 보류합니다."
      );
    if (key === "split")
      return (
        "A와 B는 각각 " +
        policy.minimum +
        "건 미만이라 판단을 보류합니다. 합쳐서 세면 다섯 번째 요청부터 경고가 뜹니다."
      );
    if (key === "boundary")
      return g.fallbacks === g.count * policy.threshold
        ? "기본 질문이 정확히 절반입니다. 기준을 넘어야 경고하므로 아직 경고하지 않습니다."
        : "기본 질문은 " +
            g.count +
            "건 중 " +
            g.fallbacks +
            "건입니다. 다음 요청을 더하면 정확히 절반이 됩니다.";
    if (key === "window" && n > policy.window)
      return (
        "앞의 " +
        (n - policy.window) +
        "건이 집계에서 빠졌습니다. 최근 " +
        policy.window +
        "건 중 기본 질문은 " +
        g.fallbacks +
        "건으로 " +
        names[g.state] +
        " 상태입니다."
      );
    if (g.state === "recovered")
      return "기본 질문 비율이 절반으로 내려가 경고를 해제합니다. 다음 요청으로 기준을 다시 넘으면 새 경고를 남깁니다.";
    if (g.state === "holding")
      return "같은 문제가 계속되고 있습니다. 경고 상태는 유지하되 같은 경고를 반복해서 남기지 않습니다.";
    if (g.state === "alert")
      return (
        "기본 질문이 절반을 넘었습니다. " +
        (steps.slice(0, n - 1).some((s) => s.global.state === "recovered")
          ? "한 번 해제된 뒤여서 새 경고를 남깁니다."
          : "처음 기준을 넘긴 시점에 경고를 한 번 남깁니다.")
      );
    return (
      "기본 질문은 최근 " +
      g.count +
      "건 중 " +
      g.fallbacks +
      "건입니다. 기준을 넘지 않아 경고하지 않습니다."
    );
  }
  function render() {
    const n = slider.valueAsNumber,
      entry = steps[n - 1];
    get("run-pos").textContent = n + " / " + steps.length;
    slider.setAttribute("aria-valuetext", steps.length + "건 중 " + n + "번째 요청");
    get("run-prev").disabled = n === 1;
    get("run-next").disabled = n === steps.length;
    const ticks = steps.map(({ fallback }, i) => {
      const mark = document.createElement("i");
      mark.dataset.kind = fallback ? "fallback" : "generated";
      mark.dataset.age = i >= n ? "future" : i < n - policy.window ? "past" : "current";
      return mark;
    });
    document.querySelector(".runevents").replaceChildren(...ticks);
    [entry.global, entry.workers.A, entry.workers.B].forEach(({ state, count, fallbacks }, i) => {
      const tag = rows[i].querySelector("strong");
      rows[i].querySelector("b").textContent = count ? fallbacks + " / " + count : "—";
      tag.textContent = count ? names[state] : "요청 없음";
      tag.className = state;
    });
    get("run-why").textContent = explain(entry, n);
  }
  function select(id) {
    key = id;
    steps = cases.get(id);
    controls.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.case === id)));
    slider.max = steps.length;
    slider.value = id === "recovery" ? 8 : id === "window" ? 21 : steps.length;
    render();
  }
  controls.forEach((b) => b.addEventListener("click", () => select(b.dataset.case)));
  slider.addEventListener("input", render);
  get("run-prev").addEventListener("click", () => {
    slider.stepDown();
    render();
  });
  get("run-next").addEventListener("click", () => {
    slider.stepUp();
    render();
  });
  select("split");
  get("run-alt").hidden = true;
  document.querySelector(".run-ui").hidden = false;
  if (location.hash === "#replay" && document.activeElement === get("replay"))
    moveTo(get("replay"));
}
startReplay().catch(() => {
  get("run-alt").hidden = false;
});

get("cp").hidden = false;
get("cp").addEventListener("click", async () => {
  const email = get("email");
  try {
    await navigator.clipboard.writeText(email.textContent.trim());
    get("status").textContent = "이메일 주소를 복사했습니다.";
  } catch {
    const range = document.createRange();
    range.selectNodeContents(email);
    const s = window.getSelection();
    s.removeAllRanges();
    s.addRange(range);
    get("status").textContent = "선택한 주소를 직접 복사해 주세요.";
  }
});
const motion = get("motion");
function motionState() {
  motion.hidden = reduced.matches;
  motion.textContent = noMotion() ? "모션 켜기" : "모션 끄기";
}
motion.addEventListener("click", () => {
  document.documentElement.classList.toggle("still");
  const url = new URL(location.href);
  url.searchParams.set("motion", noMotion() ? "off" : "on");
  history.replaceState(null, "", url);
  motionState();
});
motionState();
reduced.addEventListener("change", motionState);
reveal(location.hash, Boolean(location.hash));
const firstFocus = document.activeElement;
document.fonts.ready.then(() => {
  if (location.hash && document.activeElement === firstFocus && get(location.hash.slice(1)))
    moveTo(get(location.hash.slice(1)));
});
const nav = all("nav a");
function navState() {
  const current = nav
    .filter((a) => get(a.hash.slice(1)).getBoundingClientRect().top < innerHeight * 0.34)
    .at(-1);
  nav.forEach((a) => {
    if (current === a && !a.hasAttribute("aria-current"))
      a.setAttribute("aria-current", "location");
    else if (current !== a && a.hasAttribute("aria-current")) a.removeAttribute("aria-current");
  });
}
let queued = false;
window.addEventListener(
  "scroll",
  () => {
    if (!queued) {
      queued = true;
      requestAnimationFrame(() => {
        navState();
        queued = false;
      });
    }
  },
  { passive: true },
);
navState();
