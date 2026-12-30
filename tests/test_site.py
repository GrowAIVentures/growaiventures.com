"""Checks the website. Without an address: the files in docs. With one: the live site."""
import functools, hashlib, http.client, http.server, pathlib, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
live = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else None
failed = 0


def check(name, ok, info=""):
    global failed
    failed += not ok
    print(("OK    " if ok else "FEHLER"), name, "" if ok else f"({info})", flush=True)


def head(url):
    """Status and Location without following redirects. Certificates are verified."""
    u = urllib.parse.urlsplit(url)
    cls = http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection
    try:
        c = cls(u.netloc, timeout=20)
        c.request("GET", u.path or "/")
        r = c.getresponse()
        return r.status, r.getheader("Location", ""), r.read()
    except Exception as e:
        return 0, f"{type(e).__name__}: {e}", b""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


if live:
    host = urllib.parse.urlsplit(live).netloc
    s, loc, body = head(live + "/")
    check("Startseite antwortet über HTTPS mit gültigem Zertifikat", s == 200, f"{s} {loc}")
    want = (DOCS / "index.html").read_bytes()
    check("Live-Seite entspricht dem Repository", hashlib.sha256(body).digest() == hashlib.sha256(want).digest(), f"{len(body)} statt {len(want)} Bytes")
    s, loc, _ = head(f"http://{host}/")
    check("http leitet auf https weiter", s in (301, 308) and loc.startswith(f"https://{host}"), f"{s} {loc}")
    s, loc, _ = head(f"https://www.{host}/")
    check("www leitet auf die Hauptadresse weiter", s in (301, 308) and loc.startswith(f"https://{host}"), f"{s} {loc}")
    base = live + "/"
else:
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=DOCS))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}/"
    check("CNAME nennt die Domain", (DOCS / "CNAME").read_text().strip() == "growaiventures.com")

with sync_playwright() as p:
    b = p.chromium.launch()
    for width in (360, 390, 768, 1024, 1440):
        for loc in ("de-DE", "en-US"):
            pg = b.new_page(viewport={"width": width, "height": 800}, locale=loc)
            errors, foreign = [], []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.on("request", lambda r: None if r.url.startswith((base, "data:")) else foreign.append(r.url))
            pg.goto(base)
            pg.wait_for_function("document.fonts.status==='loaded'")
            t = f"{width}px {loc[:2]}"
            check(f"{t}: Sprache folgt dem Browser", pg.evaluate("document.documentElement.lang") == loc[:2])
            w = pg.evaluate("document.documentElement.scrollWidth")
            check(f"{t}: nichts ragt seitlich heraus", w <= width, w)
            check(f"{t}: keine Skriptfehler", not errors, errors)
            check(f"{t}: keine Aufrufe an fremde Server", not foreign, foreign)
            pg.close()

    pg = b.new_page(viewport={"width": 1280, "height": 800}, locale="en-US")
    pg.goto(base)
    pg.wait_for_function("document.fonts.status==='loaded'")
    check("Eigene Schrift ist geladen", pg.evaluate("[...document.fonts].some(f=>f.family==='Host'&&f.status==='loaded')"))
    pg.click("#de")
    check("Umschalten auf Deutsch", "KI-Ideen" in pg.locator("h1").inner_text())
    pg.reload()
    check("Sprachwahl bleibt nach dem Neuladen", pg.evaluate("document.documentElement.lang") == "de")
    pairs = pg.evaluate("[...document.querySelectorAll('main,header,footer')].map(e=>[e.querySelectorAll('[lang=en]').length,e.querySelectorAll('[lang=de]').length])")
    check("Jeder Text liegt in beiden Sprachen vor", all(a == c for a, c in pairs), pairs)
    dead = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.hash.slice(1)).filter(i=>!document.getElementById(i))")
    check("Alle Sprungmarken führen zu einem Abschnitt", not dead, dead)
    canvas = "document.getElementById('cv').toDataURL()"
    pg.click("#s1"); pg.wait_for_timeout(2100); one = pg.evaluate(canvas)
    pg.click("#s3"); pg.wait_for_timeout(2100); three = pg.evaluate(canvas)
    check("Animation wechselt von Idee zu Produkt", one != three and len(three) > 5000)
    check("RankKoala steht nur im Projektbereich mit Logo", pg.locator(".logo").count() == 1 and pg.locator("#projects .logo").count() == 1)
    check("Link zu RankKoala", pg.locator('#projects a[href="https://rankkoala.com/"]').is_visible())
    pg.click("#imprint summary" if pg.locator("#imprint").count() else "footer details:first-of-type summary")
    check("Impressum lässt sich öffnen", pg.locator("footer details[open]").count() == 1)
    b.close()

print("Alles in Ordnung" if not failed else f"{failed} Prüfungen fehlgeschlagen")
sys.exit(bool(failed))
