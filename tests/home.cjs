// 첫 화면과 프로젝트 이야기 검사. node tests/home.cjs
const { chromium } = require("playwright"), http = require("node:http"), fs = require("node:fs"), path = require("node:path"), assert = require("node:assert/strict");
const root = path.resolve(process.env.SITE_ROOT || path.join(__dirname, "..")), types = { ".mp4":"video/mp4", ".png":"image/png", ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".webp": "image/webp", ".json": "application/json", ".svg": "image/svg+xml", ".jpg": "image/jpeg" };
(async () => {
  const server = http.createServer((q, s) => {
    const f = path.join(root, decodeURIComponent(q.url.split("?")[0]).replace(/\/$/, "/index.html"));
    if (!f.startsWith(root + path.sep) || !fs.existsSync(f)) { s.statusCode = 404; return s.end(); }
    s.setHeader("content-type", types[path.extname(f)] || "application/octet-stream"); s.end(fs.readFileSync(f));
  });
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  const base = `http://127.0.0.1:${server.address().port}/`, browser = await chromium.launch(process.env.BROWSER_CHANNEL ? {channel:process.env.BROWSER_CHANNEL} : {});
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, reducedMotion: "reduce" }), errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    const at = () => page.evaluate(() => [document.querySelector(".view:not([hidden])").id, Math.round(scrollY)]);
    page.setDefaultTimeout(4000);
    const featured = ["studio", "gyeotnun", "aiieum"], cases = [...featured, "school", "flu", "sentinel"];
    const story = id => featured.includes(id) ? id + "-full" : id;
    const open = async id => { await page.goto("about:blank"); await page.goto(base+"#"+id); await page.evaluate(()=>document.fonts.ready); };
    await open("home");
    assert.deepEqual(await page.locator(".workcard .cardbody").evaluateAll(as=>as.map(a=>a.hash.slice(1))),featured);
    for (const [i,id] of cases.entries()) {
      if (i===0) await page.click(".workcard .cardbody"); else if(i===3) await open(id);
      assert.deepEqual(await at(),[id,0]);
      if (featured.includes(id)) {
        await page.click(`#${id} a[href="#${id}-brief"]`);
        assert.deepEqual(await at(), [id+"-brief",0]);
        await page.click(`#${id}-brief a[href="#${id}"]`);
        await page.click(`#${id} a[href="#${id}-full"]`);
      }
      const key=story(id);
      assert.deepEqual(await at(),[key,0]);
      for(const link of await page.$$(`#${key} .toc a`)){await link.click();assert.equal((await at())[0],key);}
      await page.click(`#${key} .next`);
      assert.deepEqual(await at(),[cases[i+1] && i!==2 ? cases[i+1] : "studio",0]);
    }
    // 이야기마다 자세한 자료 다섯 장을 차례로 보고 이야기로 돌아온다
    for (const id of cases) {
      await page.goto("about:blank"); await page.goto(base+"#"+story(id)); await page.waitForTimeout(60);
      await page.click(`#${story(id)} .shelf li:first-child a`);
      for (const key of ["problem", "persona", "journey", "arch", "risk"]) {
        assert.deepEqual(await at(), [`${id}-${key}`, 0]);
        assert.equal(await page.locator(`#${id}-${key} .tabs [aria-current=page]`).count(), 1);
        await page.click(`#${id}-${key} .next`);
      }
      assert.deepEqual(await at(), [id, 0]);
      for (const link of await page.$$eval(`#${story(id)} .dv a`, (as) => as.map((a) => a.getAttribute("href")))) {
        await open(story(id)); await page.click(`#${story(id)} .dv a[href="${link}"]`); assert.equal((await at())[0], link.slice(1));
        await page.click(`${link} .up`); assert.equal((await at())[0], id);
      }
    }
    // 움직임을 줄이도록 설정하면 저절로 재생되지 않고, 단추를 누르면 재생된다
    await page.goto("about:blank"); await page.goto(`${base}#sentinel`);
    await page.locator("#sentinel .clip").scrollIntoViewIfNeeded(); await page.waitForTimeout(500);
    assert.equal(await page.locator("#sentinel .clip.run").count(), 0);
    await page.click("#sentinel .clip .play"); assert.equal(await page.locator("#sentinel .clip.run").count(), 1);
    await page.click("#sentinel .clip .play"); assert.equal(await page.locator("#sentinel .clip.run").count(), 0);
    // 첫 화면의 네 단계와 단계표는 해당 자리로 바로 내려간다
    for (const link of await page.$$eval("#home .steps a, .wbs a", (as) => as.map((a) => a.getAttribute("href")))) {
      await page.goto("about:blank"); await page.goto(base + link); await page.waitForTimeout(60);
      assert.equal((await at())[0], story(link.slice(1).split("-")[0])); assert.ok((await at())[1] > 200, link);
    }
    await page.goto("about:blank"); await page.goto(base+"#school");
    await page.click("#school .up"); assert.equal((await at())[0], "home");
    await page.goBack(); assert.equal((await at())[0], "school");

    await page.setViewportSize({width:390,height:700});
    // 뒤로 가면 읽던 자리로 돌아온다. 이야기와 자료 사이도 같다
    for (const [from, to] of [["home", "aiieum"], ["gyeotnun", "gyeotnun-arch"]]) {
      await page.goto("about:blank"); await page.goto(`${base}#${from}`); await page.waitForTimeout(80);
      const link = page.locator(`#${from} a[href="#${to}"]:visible`).last(); await link.scrollIntoViewIfNeeded(); await page.waitForTimeout(300);
      const [, was] = await at(); assert.ok(was > 300);
      await link.click(); assert.deepEqual(await at(), [to, 0]);
      await page.waitForTimeout(300); await page.goBack(); await page.waitForTimeout(80);
      const [id, now] = await at(); assert.equal(id, from); assert.ok(Math.abs(now - was) < 4, `${was} -> ${now}`);
    }
    // 모르는 주소는 가까운 화면을 열고 까닭을 알려 준다
    for (const [from, to] of [["gyeotnun-xyz", "gyeotnun"], ["nothing", "home"]]) {
      await page.goto("about:blank"); await page.goto(`${base}#${from}`); await page.waitForTimeout(80);
      assert.equal((await at())[0], to); assert.ok(await page.isVisible(".lost"));
      await page.click(".lost a"); assert.equal((await at())[0], "home"); assert.ok(!(await page.isVisible(".lost")));
    }

    // 주소로 바로 들어오기, 예전 서류의 주소
    for (const id of cases) { await page.goto("about:blank"); await page.goto(`${base}#${id}`); await page.waitForTimeout(80); assert.deepEqual(await at(), [id, 0]); }
    for (const [from, to] of Object.entries({ s6: "gyeotnun", s10: "aiieum", s5: "studio", work: "home", s13: "home", s0: "home", about: "home" })) {
      await page.goto("about:blank"); await page.goto(`${base}#${from}`); await page.waitForTimeout(80); assert.equal((await at())[0], to, from);
    }
    for (const id of ["art", "report", "replay", "s7", "s8", "s9", "s11", "s12"]) {
      await page.goto("about:blank"); await page.goto(`${base}#${id}`); await page.waitForURL(`**/demo.html#${id}`);
      assert.ok(await page.locator(`#${id}`).count(), id);
    }
    // 화면 크기: 옆으로 넘치거나 누르기 작은 곳이 없어야 한다
    for (const width of [320, 360, 390, 430, 600, 720, 768, 1000, 1024, 1280, 1440, 1920]) {
      await page.setViewportSize({ width, height: 844 });
      await open("home");
      for (const id of ["home","plans", ...cases, ...featured.flatMap(k=>[k+"-brief",story(k)]), ...["problem", "persona", "journey", "arch", "risk"].flatMap((k) => (width % 3 ? [`gyeotnun-${k}`] : [`school-${k}`, `sentinel-${k}`]))]) {
        await page.evaluate(id=>document.querySelector('a[href="#'+id+'"]')?.click(),id);
        if ((await at())[0] !== id) await open(id);
        const r = await page.evaluate(() => ({ over: document.documentElement.scrollWidth - innerWidth, small: [...document.querySelectorAll("nav a,.btns a,.btn,.up,.steps a,.wbs a,.wall a,.toc a,.shelf a,.dv a,.play,.srcs a")].filter((e) => e.offsetWidth && e.offsetHeight < 40).length }));
        assert.deepEqual(r, { over: 0, small: 0 }, `${width} ${id} ${JSON.stringify(r)}`);
      }
    }
    assert.deepEqual(errors, []);
    console.log("이동 경로, 예전 주소, 화면 크기 12가지 통과");
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
