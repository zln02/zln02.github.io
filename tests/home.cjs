// 첫 화면과 프로젝트 페이지 검사. NODE_PATH=$(npm root -g) node tests/home.cjs
const { chromium } = require("playwright"), http = require("node:http"), fs = require("node:fs"), path = require("node:path"), assert = require("node:assert/strict");
const root = path.resolve(__dirname, ".."), types = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".webp": "image/webp", ".jpg": "image/jpeg", ".mp4": "video/mp4", ".json": "application/json" };
(async () => {
  const server = http.createServer((q, s) => {
    const f = path.join(root, decodeURIComponent(q.url.split("?")[0]).replace(/\/$/, "/index.html"));
    if (!f.startsWith(root + path.sep) || !fs.existsSync(f)) { s.statusCode = 404; return s.end(); }
    s.setHeader("content-type", types[path.extname(f)] || "application/octet-stream"); s.end(fs.readFileSync(f));
  });
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  const base = `http://127.0.0.1:${server.address().port}/`, browser = await chromium.launch(process.env.BROWSER_CHANNEL ? { channel: process.env.BROWSER_CHANNEL } : {});
  const all = ["studio", "gyeotnun", "aiieum", "flu", "sentinel", "school"];
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 800 } }), errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    page.on("response", (r) => { if (r.status() >= 400) errors.push(r.url()); });
    const at = () => page.evaluate(() => [...document.querySelectorAll(".view:not([hidden])")].map((v) => v.id).join());
    const open = async (h) => { await page.goto("about:blank"); await page.goto(base + (h ? "#" + h : "")); };
    // 첫 화면에서 여섯 프로젝트를 차례로 연다
    await open(""); assert.equal(await at(), "home");
    await page.click(".pick .go");
    for (const [i, id] of all.entries()) {
      assert.equal(await at(), id); assert.equal(await page.evaluate(() => scrollY), 0);
      assert.ok(await page.locator(`#${id} .work > li`).count() >= 3);
      await page.click(`#${id} .next`);
      assert.equal(await at(), all[(i + 1) % all.length]);
    }
    // 뒤로 가면 읽던 자리로 돌아온다
    await open(""); await page.evaluate(() => scrollTo(0, 900)); await page.waitForTimeout(250);
    await page.evaluate(() => document.querySelector('.smalls a[href="#flu"]').click()); assert.equal(await at(), "flu");
    await page.goBack(); assert.equal(await at(), "home"); assert.ok(Math.abs(await page.evaluate(() => scrollY) - 900) < 3);
    // 예전 서류에 적힌 주소도 열린다
    for (const [h, v] of Object.entries({ "studio-full": "studio", "gyeotnun-got": "gyeotnun", "aiieum-brief": "aiieum", "flu-ax": "flu", "school-risk": "school", "pick-studio": "studio", work: "home", s6: "gyeotnun", s10: "aiieum", "없는주소": "home" })) { await open(h); assert.equal(await at(), v, h); }
    await open("s7"); await page.waitForURL(/demo\.html#s7/);
    // 프로필의 기획서 링크(#plans)는 PDF로 간다
    const other = await browser.newPage(), pdf = other.waitForRequest(/plans\.pdf$/); other.goto(base + "#plans").catch(() => {}); await pdf; await other.close();
    // 네 가지 너비에서 가로로 넘치지 않는다
    for (const width of [1440, 1024, 768, 360]) {
      await page.setViewportSize({ width, height: 800 });
      for (const id of ["home", ...all]) { await open(id); assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${id} ${width}px 넘침`); }
    }
    assert.deepEqual(errors, []);
    console.log("통과: 프로젝트 6개, 예전 주소 11개와 기획서, 너비 4가지");
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
