"""Tells search engines about new pages through IndexNow (Bing, Yandex, Seznam, Naver and others).

Two steps in the deploy workflow (.github/workflows/build-github-pages.yml):

  python3 _scripts/indexnow.py diff _site/sitemap.xml   (build job, before the deploy)
      compares the new sitemap with the live one and prints the URLs to submit on one line:
      every URL that is new (a scheduled article on its publication day, a new page), and the
      articles and /insights whose lastmod changed. Other pages are left out when only their
      lastmod moved, because generated pages get the build time as lastmod.

  python3 _scripts/indexnow.py submit                   (after the deploy, URLs in INDEXNOW_URLS)
      posts them to api.indexnow.org with the key in /<key>.txt at the root of the site.

The key is public by design: IndexNow checks that the file with the key is on the site. When
the live sitemap can't be read, nothing is submitted, so a failure never submits the whole site.
"""
import glob, json, os, re, sys, urllib.request

HOST = "www.jeroenbouma.com"
SITEMAP = f"https://{HOST}/sitemap.xml"
MAX_URLS = 5000  # IndexNow takes 10,000 per request; a job output holds at most 1 MB
UA = {"User-Agent": "jeroenbouma.com deploy"}


def entries(xml):
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?", xml))


def changed(old, new):
    urls = [u for u in new if u not in old]
    urls += [u for u in new if u in old and new[u] != old[u]
             and (u.split(HOST, 1)[-1].startswith("/articles/") or u.endswith("/insights"))]
    return urls[:MAX_URLS]


def key():
    root = os.path.join(os.path.dirname(__file__), "..")
    keys = [os.path.basename(p)[:-4] for p in glob.glob(os.path.join(root, "*.txt"))
            if re.fullmatch(r"[0-9a-f]{32}", os.path.basename(p)[:-4])]
    if len(keys) != 1:
        sys.exit(f"IndexNow: expected one key file, found {len(keys)}")
    return keys[0]


def main():
    if sys.argv[1] == "diff":
        try:
            live = urllib.request.urlopen(urllib.request.Request(SITEMAP, headers=UA), timeout=30).read().decode()
        except Exception as error:
            print(f"IndexNow: live sitemap not read ({error}), nothing to submit", file=sys.stderr)
            return
        urls = changed(entries(live), entries(open(sys.argv[2]).read()))
        print(f"IndexNow: {len(urls)} URL(s) to submit", file=sys.stderr)
        print(" ".join(urls))
    elif sys.argv[1] == "submit":
        urls = os.environ.get("INDEXNOW_URLS", "").split()
        if not urls:
            print("IndexNow: nothing to submit")
            return
        k = key()
        body = json.dumps({"host": HOST, "key": k, "keyLocation": f"https://{HOST}/{k}.txt", "urlList": urls}).encode()
        request = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                         headers={**UA, "Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                print(f"IndexNow: submitted {len(urls)} URL(s), HTTP {response.status}")
        except Exception as error:  # a failed ping must not fail the deploy
            print(f"IndexNow: submit failed ({error})")
        for url in urls[:20]:
            print(" ", url)


if __name__ == "__main__":
    main()
