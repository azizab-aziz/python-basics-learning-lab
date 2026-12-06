# 02 — Variables

Store values under names, know their types, and print them. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | Three variables (text, number, true/false) printed one per line |
| `intermediate2.py` | Intermediate | One product record in six variables, their types, and a value that changes |
| `advanced1.py` | Advanced | Product total calculated with variables and f-strings |
| `advanced2.py` | Advanced | Keyboard stock update: quantity and value before and after receiving goods |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the type

| Type | Holds | Example | Use when |
|---|---|---|---|
| `str` | Text, between quotes | `"MON-001"` | SKUs, names, locations |
| `int` | Whole number | `12` | Quantities |
| `float` | Decimal number | `650.0` | Prices |
| `bool` | `True` or `False` | `True` | Yes/no facts such as "in stock" |

## Naming rules

| Rule | Good | Bad |
|---|---|---|
| Lowercase words joined with `_` | `product_name` | `ProductName` |
| No spaces | `unit_price` | `unit price` |
| Cannot start with a digit | `quantity_1` | `1_quantity` |
| Case matters | `price` is not `Price` | |

## Intermediate version: storing and checking values

**Goal:** create variables, print them, and see what type each one has.

- `intermediate1.py`: `name`, `age` and `is_student`, each printed on its own line
- `intermediate2.py`:
  - six variables for one product (`sku`, `product_name`, `location`, `quantity`, `price`, `in_stock`)
  - `print("SKU:", sku)` prints a label and a value together
  - `type()` shows `str`, `int`, `float` and `bool`
  - `quantity = 20` replaces the old value, and the name stays the same

## Advanced version: calculating with variables

**Goal:** use variables in calculations and print clean results.

- `advanced1.py`: `product_name`, `price`, `quantity` and `currency`, a `total = price * quantity`, printed with f-strings
- `advanced2.py`:
  - `quantity_now`, `value_before`, `value_after` and `value_added` are calculated before any printing
  - `f"Unit price: {price:.2f} {currency}"` puts variables inside text
  - `:.2f` shows exactly two decimals
  - `=` and `-` lines (`"=" * 40`) frame the report

## What improved from intermediate to advanced

- **Calculation:** advanced files compute new values (totals, differences) instead of only printing stored ones.
- **f-strings:** one line mixes text and variables, instead of comma-separated `print()` arguments.
- **Formatting:** `:.2f` gives money-style output with two decimals.

## What improved from version 1 to version 2

- **Intermediate:** from personal data to a warehouse product record, with types and a changing value.
- **Advanced:** from one product total to a before/after comparison with several calculated values.

## What I learned

- A variable is a name that points to a value, and `=` stores it.
- Each value has a type, and `type()` shows it.
- The same name can receive a new value, and the old one is gone.
- Calculations are done in variables first, then printed.
- (Add any mistake that really happened while running these files, such as a typo in a variable name, then delete this line.)

## Known issues / next improvements

- [ ] The prices in `advanced2.py` and `intermediate2.py` are invented sample values
- [ ] All values are typed inside the file; user input comes in topic 03
- [ ] Confirm that `python` or `py` is the command that works on this machine