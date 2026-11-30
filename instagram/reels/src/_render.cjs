
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
(async () => {
  const b = await chromium.launch(process.env.PLAYWRIGHT_CHANNEL ? { channel: process.env.PLAYWRIGHT_CHANNEL } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const f of process.argv.slice(2)) {
    await p.goto(pathToFileURL(f).href);
    await p.evaluate(() => document.fonts.ready);
    await (await p.$(".canvas")).screenshot({ path: f.replace(/\.html$/, ".png"), omitBackground: true });
  }
  await b.close();
})();
