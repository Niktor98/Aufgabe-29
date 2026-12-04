# Cheat Sheet: Python-Fehler verstehen und behandeln

Fehlermeldungen sind keine Sackgasse. Sie sagen meistens ziemlich genau:

- **welche Art von Fehler** aufgetreten ist
- **wo** der Fehler aufgetreten ist
- **warum** Python die Anweisung nicht ausführen konnte

Die wichtigste Regel für `try` und `except`:

> Nicht jeder Fehler soll abgefangen werden. Programmierfehler werden korrigiert. Erwartbare Probleme werden gezielt behandelt.


## Einen Traceback lesen

Dieses Programm erhält statt einer Zahl den Text `stark`:

```python
magnitude = float("stark")
```

Python zeigt ungefähr diese Meldung:

```text
Traceback (most recent call last):
  File "example.py", line 1, in <module>
    magnitude = float("stark")
ValueError: could not convert string to float: 'stark'
```

Lest einen Traceback zunächst **von unten nach oben**:

1. `ValueError` ist die Fehlerklasse.
2. Der Text dahinter beschreibt das konkrete Problem.
3. `example.py`, Zeile 1 zeigt die betroffene Stelle im eigenen Code.
4. Bei längeren Tracebacks sucht ihr von unten nach oben nach der letzten Zeile aus eurer eigenen Datei.

Die Fehlerklasse hinter der letzten Zeile ist häufig genau der Name, der in ein passendes `except` kommt:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Bitte eine Zahl eingeben.")
```

Das gilt aber nur, wenn die Situation erwartbar ist und das Programm sinnvoll darauf reagieren kann.


## Korrigieren oder abfangen?

| Frage | Konsequenz |
|---|---|
| Ist mein Python-Code falsch geschrieben? | Code korrigieren |
| Habe ich einen falschen Variablennamen verwendet? | Code korrigieren |
| Habe ich selbst den falschen Datentyp übergeben? | Code korrigieren |
| Kann eine Benutzereingabe ungültig sein? | eventuell mit `except` behandeln |
| Kann eine Datei fehlen? | eventuell mit `except` behandeln |
| Kann ein Netzwerkaufruf scheitern? | mit passender Netzwerk-Exception behandeln |
| Weiß ich nicht, welcher Fehler entstehen kann? | zunächst laufen lassen und Traceback lesen |

Ein `except` ist sinnvoll, wenn alle drei Aussagen stimmen:

1. Der Fehler ist an dieser Stelle **realistisch zu erwarten**.
2. Das Programm kennt eine **sinnvolle Reaktion**.
3. Der `except`-Block fängt eine **möglichst konkrete Fehlerklasse**.


## Häufige Fehler für den Einstieg

### `SyntaxError`

Python kann den Code nicht als gültige Python-Syntax lesen.

```python
if temperature > 20
    print("warm")
```

Hier fehlt der Doppelpunkt. Ein `SyntaxError` wird normalerweise nicht mit `try` behandelt. Der Code muss zuerst korrigiert werden, bevor das Programm starten kann.

Typische Ursachen:

- Doppelpunkt vergessen
- Klammer oder Anführungszeichen nicht geschlossen
- Schlüsselwort falsch geschrieben


### `IndentationError`

Die Einrückung passt nicht zur erwarteten Blockstruktur.

```python
if temperature > 20:
print("warm")
```

Auch diesen Fehler korrigieren wir im Code. Achtet besonders auf vier Leerzeichen pro Ebene und mischt Tabs und Leerzeichen nicht.


### `NameError`

Python kennt einen verwendeten Namen nicht.

```python
city = "Berlin"
print(citty)
```

Oft ist ein Tippfehler oder eine zu früh verwendete Variable die Ursache. Normalerweise korrigieren, nicht abfangen.


### `TypeError`

Eine Operation passt nicht zu den beteiligten Datentypen.

```python
message = "Magnitude: " + 3.5
```

Ein String kann hier nicht direkt mit einem Float verbunden werden. Eine mögliche Korrektur ist:

```python
message = f"Magnitude: {3.5}"
```

Ein `TypeError` weist im eigenen Code häufig auf einen Programmierfehler hin. Prüft mit `type(value)`, welchen Datentyp ein Wert wirklich hat.


### `ValueError`

Der Datentyp ist grundsätzlich erlaubt, aber der konkrete Wert kann nicht verarbeitet werden.

```python
magnitude = float("stark")
```

Bei freien Benutzereingaben ist das erwartbar und kann behandelt werden:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Bitte eine Zahl eingeben.")
```


### `KeyError`

Ein Dictionary enthält den angeforderten Schlüssel nicht.

```python
event = {"place": "Berlin"}
print(event["magnitude"])
```

Bei eigenen, festen Dictionaries deutet das oft auf einen falschen Schlüsselnamen hin. Bei externen API-Daten kann ein Feld tatsächlich fehlen. Dann sind `.get()` oder eine vorherige Prüfung häufig klarer:

```python
magnitude = event.get("magnitude")

if magnitude is None:
    print("Keine Magnitude vorhanden")
```


### `IndexError`

Die angeforderte Position existiert in einer Liste nicht.

```python
events = []
print(events[0])
```

Prüft vor dem Zugriff, ob die Liste Elemente enthält:

```python
if events:
    print(events[0])
```

Bei eigenen Schleifen ist ein `IndexError` oft ein Hinweis auf eine falsche Bereichsgrenze.


### `AttributeError`

Ein Objekt besitzt das verwendete Attribut oder die verwendete Methode nicht.

```python
events = []
events.get("first")
```

Listen besitzen keine `.get()`-Methode; Dictionaries schon. Prüft den Datentyp und die Schreibweise der Methode. Meistens wird der Code korrigiert.


### `FileNotFoundError`

Python findet die Datei am angegebenen Pfad nicht.

```python
with open("data.json", encoding="utf-8") as file:
    data = file.read()
```

Wenn eine fehlende Datei eine erwartbare Situation ist, kann sie behandelt werden:

```python
try:
    with open("data.json", encoding="utf-8") as file:
        data = file.read()
except FileNotFoundError:
    print("Die Datei data.json wurde nicht gefunden.")
```

Prüft trotzdem zuerst, ob Pfad und Dateiname richtig geschrieben sind.


### `PermissionError`

Das Programm darf eine Datei oder einen Ordner nicht lesen oder beschreiben. Prüft Pfad, Zugriffsrechte und ob vielleicht ein Ordner statt einer Datei geöffnet wurde. Behandelt den Fehler nur, wenn das Programm eine sinnvolle Alternative anbieten kann.


### `ZeroDivisionError`

Eine Zahl wurde durch null geteilt.

```python
average = total / count
```

Wenn `count` aus einer Liste berechnet wird, ist eine Prüfung meistens klarer als `try` und `except`:

```python
if count > 0:
    average = total / count
else:
    print("Kein Durchschnitt ohne Daten")
```


### `ModuleNotFoundError`

Python kann ein importiertes Modul nicht finden.

```python
import requests
```

Typische Ursachen:

- Paket wurde nicht installiert
- falsche virtuelle Umgebung ist aktiv
- Modulname wurde falsch geschrieben
- eine eigene Datei hat einen ungünstigen Namen wie `requests.py`

Das ist meistens ein Problem der Installation oder Projektstruktur und kein Fall für `except`.


### `json.JSONDecodeError`

Ein Text oder eine Datei enthält kein gültiges JSON.

```python
import json

data = json.loads("kein JSON")
```

Bei externen Dateien oder Texten kann dieser Fehler erwartet werden:

```python
try:
    data = json.loads(json_text)
except json.JSONDecodeError as error:
    print(f"Ungültiges JSON: {error}")
```


### `requests.RequestException`

Die Bibliothek `requests` fasst viele Fehler eines HTTP-Aufrufs unter dieser gemeinsamen Basisklasse zusammen.

```python
try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    print(f"API-Fehler: {error}")
```

Dazu gehören zum Beispiel Verbindungsprobleme, Timeouts und durch `raise_for_status()` sichtbar gemachte HTTP-Fehler. Für unser kleines API-Programm ist die gemeinsame Basisklasse ein sinnvoller Einstieg.


## Die richtige Fehlerklasse auswählen

### 1. Die riskante Zeile identifizieren

Fragt euch: Welche einzelne Operation kann durch äußere Einflüsse scheitern?

```python
magnitude = float(user_input)       # ungültige Eingabe möglich
file = open(path)                   # fehlende Datei möglich
response = requests.get(url)        # Netzwerkfehler möglich
```


### 2. Den Fehler während der Entwicklung sichtbar machen

Schreibt nicht vorsorglich `except Exception`. Führt den Code zunächst ohne `except` oder mit einem bekannten problematischen Wert aus und lest die letzte Zeile des Tracebacks.


### 3. Dokumentation prüfen

In der Dokumentation einer Funktion findet ihr häufig einen Abschnitt wie „Raises“ oder eine Beschreibung möglicher Exceptions. Sucht nach der Funktion und der beobachteten Fehlerklasse.


### 4. Nur den passenden Bereich umschließen

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Bitte eine Zahl eingeben.")
```

Je kleiner der `try`-Block ist, desto klarer ist, welche Zeile den Fehler verursachen kann.


### 5. Erfolgs- und Fehlerfall testen

Testet mindestens beide Wege:

- eine gültige Eingabe wie `3.2`
- eine ungültige Eingabe wie `stark`


## Sinnvoll nach einer Fehlermeldung suchen

Eine gute Suchanfrage enthält:

1. Sprache oder Bibliothek
2. genaue Fehlerklasse
3. entscheidenden Teil der Fehlermeldung
4. die gerade verwendete Funktion

Beispiele:

```text
Python ValueError could not convert string to float
Python KeyError dictionary missing key
Python json JSONDecodeError json.loads
requests ConnectTimeout requests.get
```

Beim Suchen:

- beginnt mit der offiziellen Python- oder Bibliotheksdokumentation
- entfernt persönliche Pfade, Zugangsdaten, API-Keys und unnötige konkrete Werte
- achtet darauf, dass Beispiel und Python-Version zu eurem Code passen
- kopiert nicht einfach einen großen `try`-Block, sondern versteht zuerst die Ursache
- prüft nach einer Änderung erneut den Erfolgs- und den Fehlerfall


## Mehrere erwartbare Fehler behandeln

Wenn dieselbe Reaktion für mehrere bekannte Fehler sinnvoll ist, können sie zusammengefasst werden:

```python
try:
    value = data["magnitude"]
    magnitude = float(value)
except (KeyError, TypeError, ValueError) as error:
    print(f"Magnitude konnte nicht gelesen werden: {error}")
```

Wenn die Reaktionen unterschiedlich sind, bleiben die Blöcke getrennt:

```python
try:
    value = data["magnitude"]
    magnitude = float(value)
except KeyError:
    print("Das Feld 'magnitude' fehlt.")
except (TypeError, ValueError):
    print("Die Magnitude ist keine gültige Zahl.")
```


## Diese Muster vermeiden

### Leeres `except`

```python
try:
    risky_operation()
except:
    pass
```

Dieser Code versteckt auch unerwartete Programmierfehler. Danach fehlen wichtige Hinweise für die Fehlersuche.


### Zu großer `try`-Block

```python
try:
    # viele unabhängige Schritte
    ...
except ValueError:
    print("Etwas ging schief")
```

Hier ist unklar, welche Operation den `ValueError` ausgelöst hat. Umschließt nur die relevanten Zeilen.


### Fehlermeldung ohne hilfreiche Reaktion ersetzen

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Fehler")
```

Die Meldung sollte sagen, was passiert ist und was als Nächstes möglich ist:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Bitte eine Zahl wie 3.2 eingeben.")
```


## Kurzentscheidung für den Alltag

```text
Fehler aufgetreten
│
├── eigener Schreib-, Logik- oder Typfehler?
│   └── Code korrigieren
│
└── erwartbares Problem durch Eingabe, Datei, Netzwerk oder externe Daten?
    ├── sinnvolle Reaktion möglich → konkrete Exception behandeln
    └── keine sinnvolle Reaktion    → Fehler sichtbar lassen oder weitergeben
```

Merksatz:

> Erst den Fehler verstehen, dann entscheiden, ob er korrigiert oder behandelt wird.
