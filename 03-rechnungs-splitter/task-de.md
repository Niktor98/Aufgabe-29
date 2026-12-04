# Rechnungs-Splitter

## Ziel

Teile einen Rechnungsbetrag auf mehrere Personen auf. Behandle unterschiedliche Eingabefehler so, dass das Programm nicht mit einer Fehlermeldung abbricht. Arbeite direkt in `starter.py`.

## Erwartete Ausgaben

Mit den Eingaben `84.60` und `3`:

```text
=== Rechnungs-Splitter ===
Wie hoch ist die Rechnung? 84.60
Wie viele Personen teilen die Rechnung? 3
Jede Person zahlt 28.20 Euro.
```

Mit `achtzig` als Rechnungsbetrag:

```text
Bitte gib für Betrag und Personen gültige Zahlen ein.
```

Mit `0` Personen:

```text
Die Anzahl der Personen darf nicht null sein.
```

## Aufgabe

1. Frage mit `input()` nach dem Rechnungsbetrag und der Anzahl der Personen. Speichere die Eingaben als `total_input` und `people_input`.
2. Beginne nach den Eingaben einen `try`-Block. Wandle darin `total_input` mit `float()` und `people_input` mit `int()` um.
3. Teile den Rechnungsbetrag im selben `try`-Block durch die Anzahl der Personen.
4. Gib das Ergebnis mit zwei Nachkommastellen aus.
5. Ergänze nach dem eingerückten Block `except ValueError` für eine ungültige Umwandlung. `try` und `except` stehen auf derselben Einrückungsebene.
6. Ergänze darunter einen zweiten `except`-Block für `ZeroDivisionError` mit einer eigenen Meldung.
7. Teste alle drei gezeigten Fälle.

## Hilfe zum Aufbau

Zu einem `try` können mehrere `except`-Blöcke gehören. Python verwendet im Fehlerfall den Block, dessen Fehlerklasse passt. `ZeroDivisionError` entsteht, wenn Python versucht, eine Zahl durch null zu teilen.

```python
try:
    ...  # Beide Eingaben umwandeln, dann teilen und das Ergebnis ausgeben
except ErrorClass:
    ...  # Meldung für ungültige Zahlen
except AnotherErrorClass:
    ...  # Meldung für null Personen
```

## Fertig, wenn

- eine gültige Rechnung korrekt aufgeteilt wird
- der Betrag mit zwei Nachkommastellen erscheint
- Texteingaben eine verständliche Meldung erzeugen
- null Personen eine eigene Meldung erzeugen
- das Programm in keinem der drei Fälle unkontrolliert abbricht

