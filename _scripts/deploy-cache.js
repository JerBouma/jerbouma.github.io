// A small file cache for the deploy steps that render things from the built
// site (Medium chart images, share images, the CV PDF). Each result is stored
// under a hash of everything it is made from, in .deploy-cache/<kind>/<hash>/,
// which the workflow restores before the build and saves after it. A step only
// renders what has no entry for its current hash, and prune() drops the
// entries this run didn't use, so the cache holds exactly the live results.
const crypto = require("crypto");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", ".deploy-cache");

function hash(...parts) {
  const h = crypto.createHash("sha1");
  for (const part of parts) h.update(Buffer.isBuffer(part) ? part : String(part)).update("\0");
  return h.digest("hex");
}

// the contents of files, with build stamps (?v=<build time>) taken out so an
// unchanged file hashes the same in every build
function fileText(file) {
  try { return fs.readFileSync(file, "utf8").replace(/\?v=\d+/g, ""); } catch (e) { return ""; }
}

class Cache {
  constructor(kind) {
    this.dir = path.join(ROOT, kind);
    this.used = new Set();
    this.hits = 0;
  }

  // copies the cached files of `key` to `dest` (named as in `names`); true when all were there
  get(key, dest, names) {
    const dir = path.join(this.dir, key);
    if (!names.every((n) => fs.existsSync(path.join(dir, n)))) return false;
    for (const n of names) {
      fs.mkdirSync(path.dirname(path.join(dest, n)), { recursive: true });
      fs.copyFileSync(path.join(dir, n), path.join(dest, n));
    }
    this.used.add(key);
    this.hits++;
    return true;
  }

  put(key, src, names) {
    const dir = path.join(this.dir, key);
    try {
      fs.mkdirSync(dir, { recursive: true });
      for (const n of names) fs.copyFileSync(path.join(src, n), path.join(dir, n));
      this.used.add(key);
    } catch (e) {
      // a result that can't be cached is simply rendered again next time
    }
  }

  prune() {
    if (!fs.existsSync(this.dir)) return;
    for (const entry of fs.readdirSync(this.dir)) {
      if (!this.used.has(entry)) fs.rmSync(path.join(this.dir, entry), { recursive: true, force: true });
    }
  }
}

module.exports = { Cache, hash, fileText };
