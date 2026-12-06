print("=== Rechnungs-Splitter ===")

total_input = input("Wie hoch ist die Rechnung? ")
people_input = input("Wie viele Personen teilen die Rechnung? ")

try:
    total = float(total_input)
    people = int(people_input)

    result = total / people

    print(f"Jede Person zahlt {result:.2f} Euro.")

except ValueError:
    print("Bitte gib für Betrag und Personen gültige Zahlen ein.")

except ZeroDivisionError:
    print("Die Anzahl der Personen darf nicht null sein.")
