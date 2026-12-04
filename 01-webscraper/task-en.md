# Web Scraper – Save a Webpage

Complete the web scraper from class in `starter.py`. Your program will save the downloaded HTML as a file you can open in a browser.

## Task

1. In `load_website_data(url)`, replace the bare `except` with the `requests` exception class for request failures. Use the `RequestException` section of the [error cheat sheet](../ERROR-CHEATSHEET.md#requestsrequestexception) to check the spelling.
2. In the `except` block, print a clear message and use `return None` to signal that the request failed.
3. Complete `store_data(data)`. Find the script's directory with `Path(__file__).parent`. Use `/` to build the path to `index.html` and write `data` to the file with `write_text()` and `encoding="utf-8"`.
4. Call `store_data(website_data)` only if `website_data is not None`. After saving, print the file's location.

## Testing

- Run `python3 starter.py`, enter `https://example.com/`, and open `index.html` in a browser.
- Run it again with `keine-url`. The program should print an error message and skip saving.
- From the main repository directory, run `python3 01-webscraper/starter.py`. The file should still be written next to the script.

## Optional

### Handle write errors

Handle `OSError` with a separate `try` and `except` around the write operation. Test in an empty test directory with a copy of the script and a directory named `index.html`. Print a clear message if writing fails.

### Handle HTTP errors

`requests.get()` returns a response even when the HTTP status is `404`. To treat these responses as errors, call `response.raise_for_status()` inside `try`, directly after `requests.get()` and before reading `response.text`. For an HTTP error status, it raises an `HTTPError` that your `except` block also catches.
