// Every page has a title and a description, and every link to our own files goes somewhere. Reads files only.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";

const root = new URL("../", import.meta.url);
const pages = readdirSync(root).filter((f) => f.endsWith(".html"));

for (const page of pages) {
  const html = readFileSync(new URL(page, root), "utf8");

  test(`${page}: has a title, and a description unless hidden from Google`, () => {
    assert.match(html, /<title>[^<]+<\/title>/);
    if (!/noindex/.test(html)) assert.match(html, /<meta name="description" content="[^"]+"/);
  });

  test(`${page}: links to our own pages, pictures and scripts all work`, () => {
    const broken: string[] = [];
    for (const [, link] of html.matchAll(/\b(?:href|src)="([^"]*)"/g)) {
      if (/^(https?:|mailto:|tel:|data:|#)/.test(link)) continue;
      const [path, anchor] = link.split("?")[0].split("#");
      const file = path === "/" || path === "./" ? "index.html" : path.replace(/^\.?\//, "");
      const url = new URL(file || page, root);
      if (!existsSync(url)) broken.push(link);
      else if (anchor && file.endsWith(".html") && !readFileSync(url, "utf8").includes(`id="${anchor}"`)) broken.push(link);
    }
    assert.deepEqual(broken, []);
  });
}
