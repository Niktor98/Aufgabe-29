# Cheat Sheet: Understanding and Handling Python Errors

Error messages are not a dead end. They usually tell you quite precisely:

- **what kind of error** occurred
- **where** the error occurred
- **why** Python could not execute the statement

The most important rule for `try` and `except`:

> Not every error should be caught. Programming errors are fixed. Expected problems are handled specifically.


## Reading a Traceback

This program receives the text `strong` instead of a number:

```python
magnitude = float("strong")
```

Python displays a message similar to this:

```text
Traceback (most recent call last):
  File "example.py", line 1, in <module>
    magnitude = float("strong")
ValueError: could not convert string to float: 'strong'
```

Start by reading a traceback **from bottom to top**:

1. `ValueError` is the exception class.
2. The text after it describes the specific problem.
3. `example.py`, line 1, shows the affected place in your own code.
4. In longer tracebacks, work from the bottom upwards and look for the last line from your own file.

The exception class on the last line is often exactly the name used in a matching `except` block:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Please enter a number.")
```

However, this only applies when the situation is expected and the program can respond to it meaningfully.


## Fix or Catch?

| Question | What to do |
|---|---|
| Is my Python code written incorrectly? | Fix the code |
| Did I use the wrong variable name? | Fix the code |
| Did I pass the wrong data type myself? | Fix the code |
| Can user input be invalid? | Possibly handle it with `except` |
| Can a file be missing? | Possibly handle it with `except` |
| Can a network request fail? | Handle it with a suitable network exception |
| Do I not know which error can occur? | Let it run first and read the traceback |

An `except` block is useful when all three statements are true:

1. The error is **realistically expected** at this point.
2. The program knows a **meaningful response**.
3. The `except` block catches an exception class that is **as specific as possible**.


## Common Errors for Beginners

### `SyntaxError`

Python cannot read the code as valid Python syntax.

```python
if temperature > 20
    print("warm")
```

The colon is missing here. A `SyntaxError` is not normally handled with `try`. The code must be fixed before the program can start.

Typical causes:

- missing colon
- unclosed bracket or quotation mark
- misspelled keyword


### `IndentationError`

The indentation does not match the expected block structure.

```python
if temperature > 20:
print("warm")
```

We fix this error in the code as well. Pay particular attention to four spaces per indentation level, and do not mix tabs and spaces.


### `NameError`

Python does not know a name that is being used.

```python
city = "Berlin"
print(citty)
```

A typo or a variable used too early is often the cause. Usually fix it rather than catching it.


### `TypeError`

An operation does not work with the data types involved.

```python
message = "Magnitude: " + 3.5
```

A string cannot be combined directly with a float here. One possible correction is:

```python
message = f"Magnitude: {3.5}"
```

In your own code, a `TypeError` often points to a programming error. Use `type(value)` to check which data type a value really has.


### `ValueError`

The data type is allowed in principle, but the particular value cannot be processed.

```python
magnitude = float("strong")
```

This is expected with unrestricted user input and can be handled:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Please enter a number.")
```


### `KeyError`

A dictionary does not contain the requested key.

```python
event = {"place": "Berlin"}
print(event["magnitude"])
```

With your own fixed dictionaries, this often points to an incorrect key name. With external API data, a field may genuinely be missing. In that case, `.get()` or a check beforehand is often clearer:

```python
magnitude = event.get("magnitude")

if magnitude is None:
    print("No magnitude available")
```


### `IndexError`

The requested position does not exist in a list.

```python
events = []
print(events[0])
```

Before accessing it, check whether the list contains any elements:

```python
if events:
    print(events[0])
```

In your own loops, an `IndexError` often points to an incorrect range boundary.


### `AttributeError`

An object does not have the attribute or method being used.

```python
events = []
events.get("first")
```

Lists do not have a `.get()` method; dictionaries do. Check the data type and the spelling of the method. Usually the code should be fixed.


### `FileNotFoundError`

Python cannot find the file at the given path.

```python
with open("data.json", encoding="utf-8") as file:
    data = file.read()
```

If a missing file is an expected situation, it can be handled:

```python
try:
    with open("data.json", encoding="utf-8") as file:
        data = file.read()
except FileNotFoundError:
    print("The file data.json was not found.")
```

Nevertheless, first check whether the path and file name are spelled correctly.


### `PermissionError`

The program is not allowed to read or write a file or directory. Check the path, access permissions and whether a directory may have been opened instead of a file. Only handle the error if the program can offer a meaningful alternative.


### `ZeroDivisionError`

A number was divided by zero.

```python
average = total / count
```

If `count` is calculated from a list, a check is usually clearer than `try` and `except`:

```python
if count > 0:
    average = total / count
else:
    print("Cannot calculate an average without data")
```


### `ModuleNotFoundError`

Python cannot find an imported module.

```python
import requests
```

Typical causes:

- the package was not installed
- the wrong virtual environment is active
- the module name was misspelled
- one of your own files has an unsuitable name such as `requests.py`

This is usually an installation or project structure problem and not a case for `except`.


### `json.JSONDecodeError`

A string or file does not contain valid JSON.

```python
import json

data = json.loads("not JSON")
```

This error may be expected with external files or text:

```python
try:
    data = json.loads(json_text)
except json.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")
```


### `requests.RequestException`

The `requests` library groups many errors from an HTTP request under this shared base class.

```python
try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    print(f"API error: {error}")
```

These include connection problems, timeouts and HTTP errors made visible by `raise_for_status()`. For our small API program, the shared base class is a useful starting point.


## Choosing the Right Exception Class

### 1. Identify the Risky Line

Ask yourself: Which single operation can fail due to external influences?

```python
magnitude = float(user_input)       # invalid input is possible
file = open(path)                   # the file may be missing
response = requests.get(url)        # a network error is possible
```


### 2. Make the Error Visible During Development

Do not write `except Exception` as a precaution. First run the code without `except`, or use a value that is known to cause a problem, and read the last line of the traceback.


### 3. Check the Documentation

In a function's documentation, you can often find a section such as “Raises” or a description of possible exceptions. Search for the function and the observed exception class.


### 4. Enclose Only the Relevant Section

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Please enter a number.")
```

The smaller the `try` block, the clearer it is which line can cause the error.


### 5. Test the Success and Error Cases

Test at least both paths:

- valid input such as `3.2`
- invalid input such as `strong`


## Searching Effectively After an Error Message

A good search query contains:

1. the language or library
2. the exact exception class
3. the important part of the error message
4. the function being used

Examples:

```text
Python ValueError could not convert string to float
Python KeyError dictionary missing key
Python json JSONDecodeError json.loads
requests ConnectTimeout requests.get
```

When searching:

- start with the official Python or library documentation
- remove personal paths, login details, API keys and unnecessary specific values
- make sure the example and Python version match your code
- do not simply copy a large `try` block; understand the cause first
- after making a change, test both the success and error cases again


## Handling Multiple Expected Errors

If the same response makes sense for several known errors, they can be grouped together:

```python
try:
    value = data["magnitude"]
    magnitude = float(value)
except (KeyError, TypeError, ValueError) as error:
    print(f"Magnitude could not be read: {error}")
```

If different responses are needed, keep the blocks separate:

```python
try:
    value = data["magnitude"]
    magnitude = float(value)
except KeyError:
    print("The 'magnitude' field is missing.")
except (TypeError, ValueError):
    print("The magnitude is not a valid number.")
```


## Patterns to Avoid

### Bare `except`

```python
try:
    risky_operation()
except:
    pass
```

This code also hides unexpected programming errors. Important information for debugging is then lost.


### `try` Block That Is Too Large

```python
try:
    # many independent steps
    ...
except ValueError:
    print("Something went wrong")
```

Here, it is unclear which operation caused the `ValueError`. Enclose only the relevant lines.


### Replacing the Error Message Without a Helpful Response

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Error")
```

The message should explain what happened and what can be done next:

```python
try:
    magnitude = float(user_input)
except ValueError:
    print("Please enter a number such as 3.2.")
```


## A Quick Decision for Everyday Use

```text
An error occurred
│
├── your own spelling, logic or type error?
│   └── fix the code
│
└── expected problem caused by input, a file, the network or external data?
    ├── a meaningful response is possible → handle the specific exception
    └── no meaningful response is possible → leave the error visible or pass it on
```

Rule of thumb:

> First understand the error, then decide whether it should be fixed or handled.
