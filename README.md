# growaiventures.com

Website von Grow AI Ventures, Englisch und Deutsch. Veröffentlicht über GitHub Pages aus dem Ordner `docs`.

- `docs/index.html`: die ganze Seite
- `docs/host.woff2`: Schrift Host Grotesk (SIL Open Font License)
- `docs/CNAME`: eigene Domain
- `tests/test_site.py`: Prüfungen, lokal oder gegen die Live-Adresse

## Prüfen

```
pip install playwright && playwright install chromium
python tests/test_site.py                               # Dateien aus docs
python tests/test_site.py https://growaiventures.com    # Live-Seite mit HTTPS und Weiterleitungen
```

GitHub prüft die Dateien bei jeder Änderung. Die Live-Prüfung startet unter Actions, "Live-Seite prüfen", und läuft jeden Montag.

## Vor der Freigabe für Suchmaschinen

Impressum und Datenschutzerklärung ergänzen, dann in `docs/index.html` die Zeile `<meta name="robots" content="noindex">` löschen.
