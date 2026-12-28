const { chromium } = require("playwright");
const path = require("path"),
  fs = require("fs"),
  http = require("http");
(async () => {
  const root = path.resolve(__dirname, "..");
  const server = http.createServer((req, res) => {
    let f;
    try {
      f = path.resolve(root, "." + decodeURI(req.url.split("?")[0]));
    } catch {
      res.writeHead(400);
      res.end();
      return;
    }
    if (f === root) f += "/index.html";
    if (
      (![root, path.join(root, "demo"), path.join(root, "shots"), path.join(root, "fonts")].includes(path.dirname(f))) ||
      path.basename(f).startsWith(".") ||
      !fs.existsSync(f) ||
      !fs.statSync(f).isFile()
    ) {
      res.writeHead(404);
      res.end();
      return;
    }
    let type = {
      ".html": "text/html; charset=utf-8",
      ".css": "text/css",
      ".js": "text/javascript",
      ".mp4": "video/mp4",
      ".jpg": "image/jpeg",
      ".png": "image/png",
      ".svg": "image/svg+xml",
      ".woff2": "font/woff2",
      ".json": "application/json",
    }[path.extname(f)];
    let headers = { "Content-Type": type || "text/plain", "Accept-Ranges": "bytes" };
    let size = fs.statSync(f).size;
    if (req.headers.range) {
      let [a, b] = req.headers.range.slice(6).split("-");
      let start = +a,
        end = b ? +b : size - 1;
      res.writeHead(206, {
        ...headers,
        "Content-Length": end - start + 1,
        "Content-Range": "bytes " + start + "-" + end + "/" + size,
      });
      fs.createReadStream(f, { start, end }).pipe(res);
      return;
    }
    res.writeHead(200, { ...headers, "Content-Length": size });
    fs.createReadStream(f).pipe(res);
  });
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const site = "http://127.0.0.1:" + server.address().port + "/";
  let base = site + "demo.html";
  let browser = await chromium.launch({
    channel: process.env.CHROME_CHANNEL || undefined,
    headless: true,
    args: ["--disable-background-networking", "--no-first-run"],
  });
  try {
    let page = await browser.newPage({
      viewport: { width: 1440, height: 960 },
      reducedMotion: "reduce",
      locale: "ko-KR",
    });
    page.setDefaultTimeout(4200);
    // Keep the test independent of font and network availability.
    await page.route("**/*", (route) =>
      route.request().url().startsWith(site) ? route.continue() : route.abort(),
    );
    let errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    const go = async (hash = "") => {
      await page.goto(base + hash, { waitUntil: "load", timeout: 18000 });
      await page.evaluate(() => document.fonts.ready);
    };
    const viewport = async (width, height = 900) => {
      await page.setViewportSize({ width, height });
      await page.evaluate(() => document.fonts.ready);
    };
    const audit = () =>
      page.evaluate(() => ({
        width: window.innerWidth,
        overflow: document.documentElement.scrollWidth - innerWidth,
        small: [...document.querySelectorAll("a,button,summary")].filter(
          (e) => e.offsetWidth && e.offsetHeight < 44,
        ).length,
        count: [...document.querySelectorAll("a,button,summary")].filter((e) => e.offsetWidth)
          .length,
        foot: Math.round(document.querySelector("footer")?.getBoundingClientRect().top),
        fonts: [...document.fonts].filter((f) => f.status === "loaded").length,
      }));

    const assert = require("node:assert/strict");
    const over = [],
      tooSmall = [],
      placement = [];
    // Exercise hash navigation and focus independently of viewport width.
    const hash = async (id) => {
      await page.evaluate((id) => {
        location.hash = id;
      }, id);
      await page.waitForFunction(
        (id) =>
          location.hash === "#" + id &&
          document.activeElement.id ===
            (["s1", "s2", "quant", "lab"].includes(id) ? "earlier" : id),
        id,
      );
    };
    const click = async (q) => page.locator(q).first().click();
    const val = async (q) => await page.locator(q).first().textContent();
    const read = async (q) => await page.locator(q).inputValue();
    const bad = async () => page.locator("#verdict").evaluate((e) => e.classList.contains("bad"));
    await go();
    await page.waitForSelector(".run-ui:not([hidden])", { state: "attached" });
    const sizes = [320, 360, 390, 430, 600, 760, 768, 960, 980, 1024, 1190, 1280, 1440, 1920];
    for (const w of sizes) {
      await viewport(w, w <= 600 ? 844 : 920);
      let min = 0;
      for (const id of [
        "report",
        "cases",
        "s7",
        "s10",
        "s6",
        "s9",
        "s11",
        "s5",
        "s8",
        "art",
        "replay",
        "s12",
        "about",
        "s13",
        "s0",
      ]) {
        await hash(id);
        const m = await audit();
        if (m.overflow > 0) over.push([w, id, m.overflow]);
        if (m.small > min) min = m.small;
        const [y, b] = await page.evaluate(
          (id) => [
            document.getElementById(id).getBoundingClientRect().top,
            document.querySelector("header").getBoundingClientRect().bottom,
          ],
          id,
        );
        if (id !== "s0" && (y < b - 1 || y > 800)) placement.push([w, id, Math.round(y)]);
      }
      if (min > 0) tooSmall.push([w, min]);
      await click("[data-layout=list]");
      assert.equal(await page.locator("#items").getAttribute("class"), "list");
      if ((await audit()).overflow > 0) over.push([w, "list"]);
      await click("[data-layout=grid]");
    }
    console.log({ widths: sizes.length, over, tooSmall, placement: placement.slice(0, 10) });
    assert.equal(over.length, 0);
    assert.equal(tooSmall.length, 0);
    assert.equal(placement.length, 0);
    await viewport(390, 844);
    await click(".primary");
    assert.equal(await page.evaluate(() => location.hash), "#s5");
    assert.deepEqual(await page.locator("#items .feature").evaluateAll(nodes => nodes.map(a => a.hash)), ["#s5", "#s6", "#s10"]);
    await click('.actions [href="#report"]');
    assert.equal(await page.evaluate(() => location.hash), "#report");
    for (const kind of ["graph", "text", "clean"]) {
      await click("[data-fault=" + kind + "]");
      assert.equal(await bad(), kind !== "clean");
      assert.equal(await read("#gv"), kind === "graph" ? "4.2" : "4.33");
      assert.equal(await read("#tv"), kind === "text" ? "4.2" : "4.3");
    }
    await page.fill("#gv", "1");
    await page.fill("#tv", "2");
    assert.match(await val("#verdict"), /4.33.+4.3/);
    await page.fill("#gv", "4,33");
    await page.fill("#tv", "4.30");
    assert(!(await bad()));
    await page.fill("#tv", "");
    assert.match(await val("#verdict"), /숫자/);
    await click("[data-fault=clean]");
    await click('.feature[href="#s6"]');
    assert(await page.locator("#s6").isVisible());
    await page.goBack();
    await page.waitForFunction(
      () => location.hash === "#report" && document.querySelector("#s6").hidden,
    );
    await page.goForward();
    await page.waitForSelector("#s6");
    await hash("replay");
    // Compare each UI state to the replay file verified by verify_examples.py.
    let scenarios = JSON.parse(
      fs.readFileSync(path.join(root, "demo", "quality-replay.json"), "utf8"),
    ).scenarios;
    let tested = 0;
    for (let s of scenarios) {
      await click("[data-case=" + s.id + "]");
      await page.focus("#run-step");
      await page.keyboard.press("Home");
      for (let [i, step] of s.steps.entries()) {
        if (i) await page.keyboard.press("ArrowRight");
        assert.equal(Number(await read("#run-step")), i + 1);
        const states = await page
          .locator(".run-stats strong")
          .evaluateAll((a) => a.map((e) => e.className));
        const counts = await page.locator(".run-stats b").allTextContents();
        const rows = [step.global, step.workers.A, step.workers.B];
        assert.deepEqual(
          states,
          rows.map((s) => s.state),
        );
        assert.deepEqual(
          counts,
          rows.map((s) => (s.count ? s.fallbacks + " / " + s.count : "—")),
        );
        tested += rows.length;
      }
    }
    console.log("UI states checked", tested);
    await click("[data-case=split]");
    await click("#run-prev");
    assert.equal(await read("#run-step"), "7");
    await click("#run-next");
    assert.equal(await read("#run-step"), "8");
    for (const key of ["s1", "s2", "quant", "lab"]) {
      await hash(key);
      assert(await page.locator("#earlier").isVisible());
    }
    await hash("s5");
    for (const btn of await page.locator("[data-v]").all()) {
      await btn.click();
      assert.equal(
        await page.locator(".examples video").getAttribute("src"),
        (await btn.getAttribute("data-v")) + ".mp4",
      );
      await page.locator(".examples video").evaluate(async (v) => {
        await v.play();
        v.pause();
      });
    }
    for (const [id, q] of [
      ["s8", "#v-host"],
      ["s6", "#s6 video"],
    ]) {
      await hash(id);
      await page.locator(q).evaluate((v) => v.play());
      await click(".case:not([hidden]) .casebar a");
      assert(await page.locator(q).evaluate((v) => v.paused));
    }
    for (const [block, keys] of [["art", ["art", "pair"]], ["s8", ["host", "game"]]]) {
      await hash(block);
      for (const key of keys) {
        await click('[data-choice="' + key + '"]');
        const save = page.locator("#" + block + " .download");
        assert.equal(await save.getAttribute("href"), "demo/" + key + ".mp4");
        await click('[data-start="' + key + '"]');
        await page.waitForFunction(id => document.getElementById(id).currentTime > 0, "v-" + key);
        assert.equal(await page.locator("video").evaluateAll(v => v.filter(x => !x.paused).length), 1);
      }
      await click(".case:not([hidden]) .casebar a");
      assert(await page.locator("video").evaluateAll(v => v.every(x => x.paused)));
    }
    console.log("8 media sources playable, no hidden playback");
    await page.evaluate(() =>
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: {
          writeText: async (t) => {
            window.saved = t;
          },
        },
      }),
    );
    await click("#cp");
    await page.waitForFunction(() => document.getElementById("status").textContent.length > 0);
    assert(
      await page.evaluate(
        () => window.saved === document.querySelector("#email").textContent.trim(),
      ),
    );
    assert.match(await val("#status"), /복사했습니다/);
    await page.evaluate(() => {
      navigator.clipboard.writeText = async () => {
        throw Error("blocked");
      };
    });
    await click("#cp");
    assert.match(await val("#status"), /직접/);
    await page.emulateMedia({ reducedMotion: "no-preference" });
    await click("#motion");
    assert.match(page.url(), /motion=off/);
    await click("#motion");
    assert.match(page.url(), /motion=on/);
    await page.emulateMedia({ reducedMotion: "reduce" });
    for (const target of ["#replay", "#report", "#s5"]) {
      await go("?motion=off" + target);
      await page.waitForSelector(target);
      const top = await page.locator(target).evaluate((e) => e.getBoundingClientRect().top);
      assert(top > 60 && top < 150, target + " " + top);
    }
    await go("");
    await page.keyboard.press("Tab");
    assert.equal(await page.evaluate(() => document.activeElement.className), "skip");
    await page.keyboard.press("Enter");
    assert.equal(await page.evaluate(() => document.activeElement.id), "work");
    console.log("deep links, skip link, motion, clipboard, report, history OK");
    console.log("errors:", errors);
    if (errors.length) process.exitCode = 1;
  } finally {
    await browser.close();
    server.close();
  }
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
