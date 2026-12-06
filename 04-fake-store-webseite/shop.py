import requests
from pathlib import Path

url = "https://fakestoreapi.com/products?limit=3"

try:
    response = requests.get(url)
    response.raise_for_status()
    products = response.json()

except requests.exceptions.RequestException:
    print("Fehler beim Laden der Produkte.")

else:
    cards = ""

    for product in products:
        cards += f"""
        <article class="product">
            <h2>{product["title"]}</h2>
            <p class="price">{product["price"]:.2f} €</p>
        </article>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Fake Store</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <header>
            <h1>Fake Store</h1>
        </header>
        <main class="products">
            {cards}
        </main>
    </body>
    </html>
    """

    file_path = Path(__file__).parent / "index.html"
    file_path.write_text(html, encoding="utf-8")

    print(f"Webseite wurde gespeichert: {file_path}")
