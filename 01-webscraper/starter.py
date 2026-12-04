import requests

# User nach einer Webseite fragen
def get_input():
    url = input("Die Webseite die du laden möchtest -> ")
    return url

# Den Webseiteninhalt herunterladen
def load_website_data(url):
    try:
        response = requests.get(url)
        html_data = response.text    
        return html_data
    
    except:
        print("Verbindungsfehler")
        return "Fehler"

def store_data(data):
    # Pfad erstellen
    # data in der Datei speichern
    pass

# PROGRAMM
url = get_input()
website_data = load_website_data(url)

print(website_data)

