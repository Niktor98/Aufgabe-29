import requests
from pathlib import Path

def get_input():
    url = input("Die Webseite die du laden möchtest -> ")
    return url

def load_website_data(url):
    try:
        response = requests.get(url)
        html_data = response.text
        return html_data

    except requests.exceptions.RequestException:
        print("Fehler beim Laden der Webseite.")
        return None

def store_data(data):
    file_path = Path(__file__).parent / "index.html"
    file_path.write_text(data, encoding="utf-8")
    return file_path

url = get_input()
website_data = load_website_data(url)

if website_data is not None:
    file_path = store_data(website_data)
    print(f"Datei wurde gespeichert: {file_path}")

