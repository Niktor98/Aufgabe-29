# Webscraper – Eine Webseite speichern

Ergänze in `starter.py` den Webscraper aus dem Unterricht. Am Ende kannst du das geladene HTML als Datei im Browser öffnen.

## Aufgabe

1. Ergänze in `load_website_data(url)` beim leeren `except` die Fehlerklasse aus `requests`, die Fehler beim Abruf zusammenfasst. Der Abschnitt zu `RequestException` im [Fehler-Cheat-Sheet](../FEHLER-CHEATSHEET.md#requestsrequestexception) hilft dir bei der Schreibweise.
2. Gib im `except` eine verständliche Meldung aus und verwende `return None` als Ergebnis für den fehlgeschlagenen Abruf.
3. Ergänze `store_data(data)`. Ermittle mit `Path(__file__).parent` den Ordner des Skripts. Baue daraus mit `/` den Pfad zu `index.html` und schreibe `data` mit `write_text()` und `encoding="utf-8"` in die Datei.
4. Rufe `store_data(website_data)` nur auf, wenn `website_data is not None`. Gib nach dem Speichern aus, wo die Datei liegt.

## Testen

- Starte `python3 starter.py`, gib `https://example.com/` ein und öffne `index.html` im Browser.
- Starte erneut mit `keine-url`. Das Programm soll eine Fehlermeldung ausgeben und das Speichern überspringen.
- Starte aus dem Hauptordner mit `python3 01-webscraper/starter.py`. Die Datei soll weiterhin neben dem Skript liegen.

## Freiwillig

### Schreibfehler behandeln

Behandle `OSError` mit einem eigenen `try` und `except` um den Schreibzugriff. Teste in einem leeren Testordner mit einer Kopie des Skripts und einem Ordner namens `index.html`. Gib bei einem Schreibfehler eine passende Meldung aus.

### HTTP-Fehler behandeln

`requests.get()` liefert auch bei einem HTTP-Status wie `404` eine Antwort. Wenn du solche Antworten als Fehler behandeln möchtest, rufe im `try` direkt nach `requests.get()` und vor `response.text` die Methode `response.raise_for_status()` auf. Bei einem Fehlerstatus löst sie einen `HTTPError` aus, den dein `except` ebenfalls abfängt.
