/**
 * PDF Generator for /portfolio-book
 * Uses Puppeteer to capture the page and export as A4 PDF
 *
 * Usage: node generate-pdf.mjs
 * Output: Interface-on-Paper-Lay-Liu-2026.pdf
 */

import puppeteer from "puppeteer";
import { fileURLToPath } from "url";
import path from "path";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const OUTPUT = path.join(__dirname, "Interface-on-Paper-Lay-Liu-2026.pdf");
const URL = "http://localhost:3456/portfolio-book";

(async () => {
  console.log("Launching browser...");
  const browser = await puppeteer.launch({
    headless: true,
    args: [
      "--no-sandbox",
      "--disable-setuid-sandbox",
      "--disable-dev-shm-usage",
      "--disable-gpu",
    ],
  });

  const page = await browser.newPage();

  // Set viewport to simulate desktop
  await page.setViewport({
    width: 1440,
    height: 900,
    deviceScaleFactor: 2,
  });

  console.log(`Navigating to ${URL}...`);
  await page.goto(URL, {
    waitUntil: "networkidle0",
    timeout: 30000,
  });

  // Wait for animations and lazyloaded content
  await page.evaluate(async () => {
    await new Promise((resolve) => setTimeout(resolve, 2000));
    // Scroll through the page to trigger all IntersectionObserver animations
    const totalHeight = document.body.scrollHeight;
    const steps = 20;
    for (let i = 0; i <= steps; i++) {
      window.scrollTo(0, (totalHeight / steps) * i);
      await new Promise((r) => setTimeout(r, 150));
    }
    window.scrollTo(0, 0);
    await new Promise((r) => setTimeout(r, 1000));
  });

  console.log("Generating PDF...");
  await page.pdf({
    path: OUTPUT,
    format: "A4",
    printBackground: true,
    margin: {
      top: "12mm",
      bottom: "12mm",
      left: "12mm",
      right: "12mm",
    },
    displayHeaderFooter: false,
    preferCSSPageSize: true,
  });

  await browser.close();
  console.log(`\n✅ PDF generated: ${OUTPUT}`);
  console.log(`   File size: ${(await import("fs")).statSync(OUTPUT).size / 1024 / 1024} MB`);
})();
