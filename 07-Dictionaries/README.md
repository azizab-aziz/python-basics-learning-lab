# 07 — Dictionaries

Store related values under names, and find them by name. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | One product dictionary, printing one value by its key |
| `intermediate2.py` | Intermediate | One product record shown, changed, searched, shortened and looped |
| `advanced1.py` | Advanced | A list of product dictionaries with a value per product and a total |
| `advanced2.py` | Advanced | Inventory dictionary keyed by SKU, with a report, stock receiving and low-stock list |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the dictionary operation

| I want to | Use | Example |
|---|---|---|
| Create a dictionary | `{ key: value }` | `product = {"name": "Monitor", "quantity": 12}` |
| Read a value | `[key]` | `product["name"]` |
| Read a value that may be missing | `.get(key, default)` | `product.get("barcode", "not set")` |
| Change a value | `[key] = value` | `product["quantity"] = 20` |
| Add a new field | `[key] = value` | `product["supplier"] = "TechSupply"` |
| Check if a key exists | `in` | `"location" in product` |
| Delete a field | `del` | `del product["supplier"]` |
| Count the fields | `len()` | `len(product)` |
| Visit every key and value | `.items()` | `for key, value in product.items():` |

`in` checks the **keys**, not the values. Changing a value and adding a field use the same syntax: if the key exists it is updated, and if not it is created.

## Choosing the structure

| I need | Use | Where |
|---|---|---|
| One record with named fields | Dictionary | `intermediate1.py`, `intermediate2.py` |
| Many records to loop over in order | List of dictionaries | `advanced1.py` |
| To find a record directly by its SKU | Dictionary of dictionaries | `advanced2.py` |

In `advanced2.py`, `inventory["MON-001"]["quantity"]` reads one product's quantity without any loop. The first pair of brackets picks the product, and the second picks the field.

## Common errors

| Mistake | Error |
|---|---|
| Reading a key that does not exist, for example `product["barcode"]` | `KeyError` |
| Wrong letter case, for example `product["Name"]` | `KeyError`, because keys are case-sensitive |
| A missing comma between two fields | `SyntaxError` |
| Using `in` to look for a value instead of a key | Returns `False` for a value that exists |

## Intermediate version: working with one record

**Goal:** create a dictionary and change it step by step.

- `intermediate1.py`: a product with `name`, `quantity` and `price`, and one value printed with `product["name"]`
- `intermediate2.py`:
  - a record for `MON-001` with `sku`, `name`, `location`, `quantity` and `price`
  - values read by key, then `quantity` changed and a `supplier` field added
  - `.get("barcode", "not set")` and `in` check for fields safely
  - `del` removes the supplier, and `len()` counts the five fields that remain
  - `.items()` prints every key and value

## Advanced version: many products

**Goal:** hold several products, report on them, and update them.

- `advanced1.py`:
  - a list of two product dictionaries
  - a `for` loop that calculates the value of each product and adds it to `total_value`
  - an f-string line per product and a final total
- `advanced2.py`:
  - six products stored under their SKU, each as a dictionary with `name`, `quantity` and `price`
  - `.items()` loops over SKU and product together, to print the report and add up the total value
  - a `while` loop reads a SKU, checks `in inventory`, and adds the received quantity directly with `inventory[sku]["quantity"] += received`
  - `.strip().upper()` accepts `mon-001` and `MON-001` alike, and `done` ends the session in any letter case
  - a low-stock section lists every product below the reorder level of 10

## What improved from intermediate to advanced

- **Many records:** the advanced files hold several products instead of one.
- **Calculation:** each product contributes to a total value.
- **Updating by key:** `advanced2.py` finds a product by its SKU instead of looping to look for it.

## What improved from version 1 to version 2

- **Intermediate:** from reading one value to adding, changing, searching, deleting and looping through fields.
- **Advanced:** from a list that must be searched to a dictionary keyed by SKU, with a report, input rules and a low-stock check.

## What I learned

- A dictionary links a key to a value, and the key finds the value directly.
- Reading a missing key stops the script with `KeyError`, so use `in` or `.get()` when a key might not exist.
- A value can itself be a dictionary, which gives records inside a record collection.
- `.items()` gives both the key and the value in a `for` loop.
- A dictionary keyed by SKU avoids the problem from topic 06, where two lists could fall out of step.
- (Add any mistake that really happened while running these files, then delete this line.)

## Known issues / next improvements

- [ ] Wrong input such as `abc` as a quantity still crashes with `ValueError`; handled in topic 10
- [ ] The data disappears when the script ends; saving it to a file comes in topic 09
- [ ] `advanced2.py` uses one reorder level (10) for every product
- [ ] `advanced1.py` assumes every product has `name`, `quantity` and `price`, so a missing key would give `KeyError`
- [ ] `advanced1.py` prints values without two decimals
- [ ] The report loop and the low-stock loop repeat the same pattern; functions (topic 08) will remove the repetition
- [ ] The supplier `TechSupply` and the prices are sample values