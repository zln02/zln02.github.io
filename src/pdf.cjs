// 첫 화면과 대표 프로젝트 3개를 portfolio.pdf 로 만든다. NODE_PATH=$(npm root -g) node src/pdf.cjs
const { chromium } = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const types = { ".html": "text/html; charset=utf-8", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split("?")[0]), f = path.join(__dirname, "..", u === "/" ? "index.html" : u);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); r.end(d); });
}).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage();
  const at = "http://localhost:" + server.address().port + "/";
  await p.goto(at);
  await p.evaluate(async () => {
    document.querySelector("#aiieum .wrap").append(document.querySelector("#about")); // 소개는 맨 뒤에 싣는다
    document.querySelectorAll("img").forEach((i) => { i.loading = "eager"; });
    // 종이에서는 사이트 주소로 이어지게 한다
    document.querySelectorAll('a[href^="demo.html"]').forEach((a) => { a.href = "https://zln02.github.io/" + a.getAttribute("href"); });
    document.querySelectorAll('a[href^="#"]').forEach((a) => a.setAttribute("href", "https://zln02.github.io/" + a.getAttribute("href")));
    await Promise.all([...document.images].map((i) => i.decode().catch(() => 0)));
    await document.fonts.ready;
  });
  await p.pdf({ path: path.join(__dirname, "..", "portfolio.pdf"), preferCSSPageSize: true, printBackground: true });
  await b.close(); server.close();
  console.log("만듦: portfolio.pdf");
});
