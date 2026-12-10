# 04 — Conditionals

Make the program choose what to do based on a condition. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | Stock status from a fixed quantity: out of stock, low stock or available |
| `intermediate2.py` | Intermediate | Stock record with a reorder level, a status verdict and a picking decision |
| `advanced1.py` | Advanced | Typed quantity checked against four rules, with a fixed reorder level |
| `advanced2.py` | Advanced | Stock check form: SKU, quantity and reorder level, five rules and an order suggestion |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the condition

| I want to check | Operator | Example |
|---|---|---|
| Equal to | `==` | `quantity == 0` |
| Not equal to | `!=` | `quantity != 0` |
| Less than | `<` | `quantity < reorder_level` |
| Greater than | `>` | `quantity > capacity` |
| Less than or equal | `<=` | `quantity <= 5` |
| Greater than or equal | `>=` | `quantity >= 10` |
| At least one side true | `or` | `quantity < 0 or reorder_level < 0` |

A single `=` stores a value. A double `==` compares two values.

## Branches

| Keyword | Meaning |
|---|---|
| `if` | The first condition to test |
| `elif` | Tested only if every earlier condition was false |
| `else` | Runs when no condition above was true |

Python runs **only the first branch that matches**, so the order of the rules matters. Each condition ends with `:` and the code under it is indented.

## Intermediate version: reading a quantity

**Goal:** show a stock status based on a quantity.

- `intermediate1.py`: `quantity = 5` and one `if / elif / else` chain with `==` and `<`
- `intermediate2.py`:
  - a record with `sku`, `quantity` and `reorder_level`, printed before the verdict
  - the status chain uses the variable `reorder_level` instead of a typed number
  - a second, independent `if / else` for picking, using `!=`

## Advanced version: validating input and applying rules

**Goal:** check typed values against several rules and react to each one.

- `advanced1.py`: `int(input(...))` for the quantity, a fixed `reorder_level = 10`, and four rules (negative, zero, low, sufficient)
- `advanced2.py`:
  - typed `sku`, `quantity` and `reorder_level`
  - `quantity < 0 or reorder_level < 0` rejects negative values with `or`
  - a capacity limit (`capacity = 100`) warns when the quantity is too high
  - low stock calculates how many units to order (`target_level - quantity`) inside the branch

### Rule order in `advanced2.py`

| Order | Rule | Why it comes here |
|---|---|---|
| 1 | Negative values | No other rule makes sense with them |
| 2 | Above capacity | A limit check before the stock levels |
| 3 | Quantity is zero | More specific than "low" |
| 4 | Quantity below reorder level | Would also match zero if it came earlier |
| 5 | Everything else | Stock is sufficient |

## What improved from intermediate to advanced

- **Input:** the quantity comes from the user instead of being typed in the file.
- **Validation:** impossible values (negative, above capacity) are rejected before the stock rules run.
- **Action:** the advanced version suggests what to do, for example how many units to order.

## What improved from version 1 to version 2

- **Intermediate:** from one fixed quantity to a record with a reorder level and two separate decisions.
- **Advanced:** from four rules with a fixed reorder level to five rules with a typed reorder level, a capacity warning and an order calculation.

## What I learned

- An `if` chain runs only the first matching branch, so the order of the rules decides the result.
- `==` compares and `=` stores. Writing `=` inside an `if` is a `SyntaxError`.
- A condition ends with `:` and its code is indented.
- Checking invalid values first keeps the other rules simple.
- (Add any mistake that really happened while running these files, then delete this line.)

## Known issues / next improvements

- [ ] Wrong input such as `abc` still crashes with `ValueError`; handled in topic 10 with error handling
- [ ] In `advanced2.py`, `capacity = 100` and the target of twice the reorder level are sample values
- [ ] A reorder level of `0` with a quantity of `0` suggests ordering `0` units
- [ ] `advanced1.py` uses a fixed reorder level of `10` for every product
- [ ] The rules are repeated by hand; loops (topic 05) and functions (topic 08) will remove the repetition