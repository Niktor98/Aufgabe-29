# Bill Splitter

## Goal

Split a bill between several people. Handle different input errors so the program does not stop with a traceback. Work directly in `starter.py`.

## Expected output

With the inputs `84.60` and `3`:

```text
=== Bill Splitter ===
What is the total bill? 84.60
How many people are sharing the bill? 3
Each person pays 28.20 euros.
```

With `eighty` as the total:

```text
Please enter valid numbers for the total and the number of people.
```

With `0` people:

```text
The number of people must not be zero.
```

## Task

1. Use `input()` to ask for the total bill and the number of people. Store the inputs as `total_input` and `people_input`.
2. Start a `try` block after reading the inputs. Inside it, convert `total_input` with `float()` and `people_input` with `int()`.
3. Divide the total by the number of people inside the same `try` block.
4. Display the result with two decimal places.
5. After the indented block, add `except ValueError` for an invalid conversion. Align `except` with `try`.
6. Below that, add a second `except` block for `ZeroDivisionError` with its own message.
7. Test all three cases shown above.

## Help with the structure

One `try` can have multiple `except` blocks. If an error occurs, Python runs the block that matches the exception class. `ZeroDivisionError` occurs when Python tries to divide a number by zero.

```python
try:
    ...  # Convert both inputs, then divide and display the result
except ErrorClass:
    ...  # Message for invalid numbers
except AnotherErrorClass:
    ...  # Message for zero people
```

## Done when

- a valid bill is split correctly
- the result has two decimal places
- text input produces a clear message
- zero people produces its own message
- none of the three cases stops with an unhandled error

