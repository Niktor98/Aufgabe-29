# Fake Store Website

Start with the empty `shop.py`, load products from the Fake Store you used before, and build a small webpage. The `style.css` stylesheet is ready to use.

## Task

1. Load `https://fakestoreapi.com/products?limit=3` with `requests.get()`. Check the HTTP status with `response.raise_for_status()` and read the product list with `response.json()`.
2. Put those three steps in one `try` block. Catch `requests.exceptions.RequestException` and print a clear message if something goes wrong. This includes cases where `response.json()` cannot read the response as JSON. Build and save the webpage only after loading succeeds.
3. Start with an empty string and loop through the product list. Each product is a dictionary with keys including `title` and `price`. Build one HTML card as a string for each product and append it to the string you are collecting. Format the price to two decimal places.
4. Put the cards into a complete HTML document. Use `<!DOCTYPE html>`, `html`, `head`, and `body`, set the character encoding with `<meta charset="UTF-8">`, and link `style.css` in the `head`. In the `body`, put a heading in a `header` and the cards in `<main class="products">`.
5. As in the web scraper, use `Path(__file__).parent` to build the path to `index.html` next to `shop.py`. Write the finished HTML string to the file with `write_text()` and UTF-8 encoding.

## Help with the HTML string

An f-string inserts values inside curly braces. Use `+=` to append more text to a string on each pass through a loop. This example builds HTML for a list of cities.

```python
items = ""
for city in ["Bremen", "Köln"]:
    items += f"<li>{city}</li>\n"
```

Use the CSS classes `product` and `price` for your product cards. One card has this structure.

```html
<article class="product">
    <h2>PRODUCT TITLE</h2>
    <p class="price">PRICE</p>
</article>
```

You can use a triple-quoted f-string for HTML spanning several lines. Insert the cards you collected into the HTML string for the complete document.

## Testing

- Run `python3 shop.py`. Open `index.html` in a browser and check that each card shows a title and a price with two decimal places and that the CSS loads.
- Temporarily set the URL to `keine-url`. The program should print an error message and skip saving. Restore the shop URL afterward.

See the [error cheat sheet](../ERROR-CHEATSHEET.md#requestsrequestexception) for help with the exception class.
