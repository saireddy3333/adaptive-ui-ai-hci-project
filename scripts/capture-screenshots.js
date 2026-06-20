const fs = require("fs");
const http = require("http");
const path = require("path");
const { chromium } = require("playwright");

const root = path.resolve(__dirname, "..");
const screenshotDir = path.join(root, "screenshots");
const port = Number(process.env.PORT || 3000);
const baseUrl = `http://127.0.0.1:${port}`;

const mimeTypes = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".png": "image/png"
};

function startServer() {
  const server = http.createServer((request, response) => {
    const url = new URL(request.url, baseUrl);
    const safePath = path.normalize(decodeURIComponent(url.pathname)).replace(/^(\.\.[/\\])+/, "");
    const requestedPath = safePath === "/" ? "/index.html" : safePath;
    const filePath = path.join(root, requestedPath);

    if (!filePath.startsWith(root)) {
      response.writeHead(403);
      response.end("Forbidden");
      return;
    }

    fs.readFile(filePath, (error, data) => {
      if (error) {
        response.writeHead(404);
        response.end("Not found");
        return;
      }

      response.writeHead(200, {
        "Content-Type": mimeTypes[path.extname(filePath)] || "application/octet-stream"
      });
      response.end(data);
    });
  });

  return new Promise((resolve) => {
    server.listen(port, "127.0.0.1", () => resolve(server));
  });
}

async function choose(page, selector, value) {
  await page.selectOption(selector, value);
  await page.waitForTimeout(250);
}

async function capture(page, fileName) {
  await page.screenshot({
    path: path.join(screenshotDir, fileName),
    fullPage: true
  });
}

async function run() {
  fs.mkdirSync(screenshotDir, { recursive: true });
  const server = await startServer();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 1100 }, deviceScaleFactor: 1 });

  try {
    await page.goto(baseUrl, { waitUntil: "networkidle" });
    await page.evaluate(() => localStorage.clear());
    await page.reload({ waitUntil: "networkidle" });
    await capture(page, "01-default-dashboard.png");

    await choose(page, "#userLevel", "beginner");
    await choose(page, "#accessibilityMode", "large_text");
    await capture(page, "02-beginner-large-text.png");

    await choose(page, "#userLevel", "advanced");
    await choose(page, "#goal", "deep_focus");
    await choose(page, "#accessibilityMode", "default");
    await page.click('[data-task="Focus block"]');
    await capture(page, "03-advanced-focus-mode.png");

    await choose(page, "#accessibilityMode", "high_contrast");
    await capture(page, "04-high-contrast-adaptation.png");

    await page.reload({ waitUntil: "networkidle" });
    await capture(page, "05-returning-user-localstorage.png");
  } finally {
    await browser.close();
    server.close();
  }
}

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
