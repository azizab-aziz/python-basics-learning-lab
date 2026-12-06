# 03 — Input and output

Ask the user for data, convert it to the right type, and print a clear result. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | Asks for a name and a city and prints a greeting |
| `intermediate2.py` | Intermediate | Receiving note from four text answers, plus the type `input()` returns |
| `advanced1.py` | Advanced | Product value calculated from a typed name, price and quantity |
| `advanced2.py` | Advanced | Receiving form with a price and two quantities, and a before/after report |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the conversion

| What the user types | Convert with | Example | Result |
|---|---|---|---|
| Text (SKU, name, location) | nothing | `sku = input("SKU: ")` | `"MON-001"` |
| Whole number (quantity) | `int()` | `int(input("Quantity: "))` | `25` |
| Decimal number (price) | `float()` | `float(input("Price: "))` | `120.5` |

`input()` always returns text, even when the user types digits. `"25"` is text and `25` is a number, and only the number can be used in a calculation.

## What happens with wrong input

| Typed | Where | Result |
|---|---|---|
| `abc` | `int()` or `float()` | `ValueError` |
| `12,5` | `float()` | `ValueError`, because Python wants a dot (`12.5`) |
| `10.5` | `int()` | `ValueError`, because `int()` rejects decimals |

This is expected at this stage and is fixed later (see Known issues).

## Intermediate version: asking for text

**Goal:** collect answers and display them.

- `intermediate1.py`: two `input()` calls and one f-string greeting
- `intermediate2.py`:
  - four text questions (`sku`, `product_name`, `location`, `received_by`) with example hints in the prompts
  - a "Receiving note" printed with `print("SKU:", sku)`
  - an f-string sentence that combines all four answers
  - `type(sku)` proves that `input()` returned `str`

## Advanced version: asking for numbers

**Goal:** convert answers to numbers, calculate, and report.

- `advanced1.py`: `float(input(...))` for the price, `int(input(...))` for the quantity, `total = price * quantity`, one f-string with `:.2f`
- `advanced2.py`:
  - a titled form: `sku` and `product_name` as text, `price` as `float`, `quantity_before` and `received` as `int`
  - `quantity_now`, `value_now` and `value_added` are calculated before printing
  - a "Receiving report" with stock before, received, stock now and values in TND

## What improved from intermediate to advanced

- **Conversion:** advanced files turn typed text into `int` and `float` so Python can calculate.
- **Result:** the output is a calculation (stock and value), not a copy of the answers.
- **Layout:** the report has a title, sections and two-decimal money values.

## What improved from version 1 to version 2

- **Intermediate:** from a personal greeting to a warehouse receiving note with a type check.
- **Advanced:** from one total to a before/after stock report with several calculated values.

## What I learned

- `input()` shows a question and returns what the user typed, always as text.
- `int()` and `float()` convert text to numbers, and the wrong text stops the script with an error.
- A good prompt tells the user what to type (for example `SKU (for example MON-001): `).
- Run input scripts in a terminal, not in an output-only panel.
- (Add any mistake that really happened while running these files, then delete this line.)

## Known issues / next improvements

- [ ] Wrong input such as `abc` crashes the script; add checks with conditionals (topic 04) and error handling (topic 10)
- [ ] A negative quantity is accepted without any warning
- [ ] A price with a decimal comma (`12,5`) is rejected
- [ ] Extra spaces in an answer are kept; clean them with string methods later