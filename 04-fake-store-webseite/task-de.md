# Fake Store als Webseite

Lade in der leeren `shop.py` Produkte aus dem bekannten Fake Store und erstelle daraus eine kleine Webseite. Das Stylesheet `style.css` liegt bereit.

## Aufgabe

1. Lade `https://fakestoreapi.com/products?limit=3` mit `requests.get()`. Prüfe den HTTP-Status mit `response.raise_for_status()` und lies die Produktliste mit `response.json()` aus.
2. Fasse diese drei Schritte in einem `try` zusammen. Behandle `requests.exceptions.RequestException` und gib bei einem Fehler eine verständliche Meldung aus. Dazu zählt auch der Fall, dass `response.json()` die Antwort nicht als JSON lesen kann. Baue und speichere die Webseite erst nach erfolgreichem Laden.
3. Starte mit einem leeren String und gehe die Produktliste in einer Schleife durch. Jedes Produkt ist ein Dictionary mit unter anderem `title` und `price`. Baue für jedes Produkt eine HTML-Karte als String und hänge sie an den bisherigen String an. Formatiere den Preis mit zwei Nachkommastellen.
4. Setze die Karten in ein vollständiges HTML-Dokument ein. Verwende `<!DOCTYPE html>`, `html`, `head` und `body`, setze die Zeichenkodierung mit `<meta charset="UTF-8">` und binde `style.css` im `head` ein. Im `body` stehen eine Überschrift im `header` und die Karten in `<main class="products">`.
5. Baue wie beim Webscraper mit `Path(__file__).parent` den Pfad zu `index.html` neben `shop.py`. Schreibe den fertigen HTML-String mit `write_text()` und UTF-8 in die Datei.

## Hilfe zum HTML-String

In einem f-String setzt Python die Werte in den geschweiften Klammern ein. Mit `+=` hängst du in jeder Runde Text an den vorhandenen String an. Hier entsteht zum Beispiel HTML für eine Liste von Städten.

```python
items = ""
for city in ["Bremen", "Köln"]:
    items += f"<li>{city}</li>\n"
```

Für deine Produktkarten benutzt du die CSS-Klassen `product` und `price`. Der Aufbau einer Karte sieht so aus.

```html
<article class="product">
    <h2>PRODUKTTITEL</h2>
    <p class="price">PREIS</p>
</article>
```

Für mehrere HTML-Zeilen kannst du einen f-String mit dreifachen Anführungszeichen verwenden. Setze die gesammelten Karten in den HTML-String für das ganze Dokument ein.

## Testen

- Starte `python3 shop.py`. Öffne `index.html` im Browser und prüfe, ob jede Karte einen Titel und einen Preis mit zwei Nachkommastellen zeigt und das CSS geladen wird.
- Setze die URL zum Test auf `keine-url`. Das Programm soll eine Fehlermeldung ausgeben und das Speichern überspringen. Setze danach die Shop-URL wieder ein.

Hilfe zur Fehlerklasse findest du im [Fehler-Cheat-Sheet](../FEHLER-CHEATSHEET.md#requestsrequestexception).
