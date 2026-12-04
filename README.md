# Tagesaufgaben – Exceptions und Fehlerbehandlung

Heute ergänzt ihr den Webscraper aus dem Unterricht, entscheidet in Beispielsituationen über den Umgang mit Fehlern und baut aus Shopdaten eine kleine HTML-Seite.

## Lernstrecke

1. **Webscraper** – Ergänzt den Fehler beim Abruf und speichert das geladene HTML als Datei. [Deutsch](01-webscraper/task-de.md) · [English](01-webscraper/task-en.md)
2. **Fehler einordnen** – Entscheidet anhand von Situationen, ob ihr einen Fehler mit `except` abfangt oder den Code korrigiert. [Deutsch](02-fehler-einordnen/task-de.md) · [English](02-fehler-einordnen/task-en.md)
3. **Rechnungs-Splitter** – Behandelt zwei Fehlerarten mit einem `try` und zwei `except`-Blöcken. [Deutsch](03-rechnungs-splitter/task-de.md) · [English](03-rechnungs-splitter/task-en.md)
4. **Fake Store als Webseite** – Ladet JSON-Daten und erzeugt daraus eine HTML-Seite mit Produktkarten. [Deutsch](04-fake-store-webseite/task-de.md) · [English](04-fake-store-webseite/task-en.md)

Das Fehler-Cheat-Sheet hilft euch bei der Wahl der Fehlerklasse. [Deutsch](FEHLER-CHEATSHEET.md) · [English](ERROR-CHEATSHEET.md)

## Arbeitsablauf

```bash
git clone <URL-des-Repositories> ILP-29-excepts
cd ILP-29-excepts
git switch solution
```

Richtet im geklonten Ordner eine virtuelle Umgebung ein und installiert `requests` für Webscraper und Fake Store.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install requests
```

Startet die Skripte beim Testen im jeweiligen Aufgabenordner. Wechselt für den Commit zurück in den Hauptordner und fügt eure Lösungen hinzu.

```bash
git add 01-webscraper/starter.py 02-fehler-einordnen/antworten.md
git add 03-rechnungs-splitter/starter.py 04-fake-store-webseite/shop.py
git commit -m "Tagesaufgaben"
git push -u origin solution
```
