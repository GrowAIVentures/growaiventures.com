# growaiventures.com

Website von Grow AI Ventures, Englisch und Deutsch. Veröffentlicht über GitHub Pages aus dem Ordner `docs`.

## 🔗 Links

| Seite | Link |
|---|---|
| Website | [growaiventures.com](https://growaiventures.com/) |
| Projekte | [growaiventures.com/#projects](https://growaiventures.com/#projects) |
| Arbeitsweise | [growaiventures.com/#approach](https://growaiventures.com/#approach) |
| Kontakt | [growaiventures.com/#contact](https://growaiventures.com/#contact) |
| Vorschau auf Vercel (nur mit eigener Anmeldung) | [growaiventures.vercel.app](https://growaiventures.vercel.app/) |
| RankKoala, Deutsch | [rankkoala.com](https://rankkoala.com/) |
| RankKoala, Englisch | [rankkoala.com/en](https://rankkoala.com/en) |

| Verwaltung | Link |
|---|---|
| Seiteninhalt bearbeiten | [docs/index.html](docs/index.html) |
| GitHub Pages und Domain | [Einstellungen](https://github.com/GrowAIVentures/growaiventures.com/settings/pages) |
| Prüfungen | [Actions](https://github.com/GrowAIVentures/growaiventures.com/actions) |
| Domains bei Dynadot | [Dynadot](https://www.dynadot.com/account/domain/name/list.html) |

## Aufbau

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
