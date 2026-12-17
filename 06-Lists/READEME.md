# 06 — Lists

Store several values under one name and work with them. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | A product list printed with a `for` loop |
| `intermediate2.py` | Intermediate | SKU list shown, extended, reduced, looped and searched |
| `advanced1.py` | Advanced | Product entry program that builds a numbered inventory until the user types `done` |
| `advanced2.py` | Advanced | Stock entry with product and quantity lists, input rules, a report and a low-stock section |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the list operation

| I want to | Use | Example |
|---|---|---|
| Create a list | `[ ]` | `skus = ["LAP-001", "MON-001"]` |
| Start with an empty list | `[]` | `products = []` |
| Read one item | index | `skus[0]` |
| Read the last item | negative index | `skus[-1]` |
| Count the items | `len()` | `len(skus)` |
| Add an item at the end | `append()` | `skus.append("SCN-001")` |
| Delete an item | `remove()` | `skus.remove("KBD-001")` |
| Check if an item exists | `in` | `"MON-001" in skus` |
| Add up numbers | `sum()` | `sum(quantities)` |
| Visit every item | `for` | `for sku in skus:` |
| Visit every item with its number | `enumerate()` | `for index, product in enumerate(products, start=1):` |

## Reading an index

| List | `[0]` | `[1]` | `[-1]` | `len()` |
|---|---|---|---|---|
| `["LAP-001", "MON-001", "KBD-001"]` | `LAP-001` | `MON-001` | `KBD-001` | `3` |

Indexes start at **0**, and the last valid index is `len() - 1`.

## Common errors

| Mistake | Error |
|---|---|
| Index too high, for example `skus[10]` | `IndexError: list index out of range` |
| `remove()` with an item that is not in the list | `ValueError` |
| `products = []` placed inside the loop | The list is emptied at every round |

## Intermediate version: working with a list

**Goal:** create a list and change it step by step.

- `intermediate1.py`: a list of three products and a `for` loop that prints each one
- `intermediate2.py`:
  - a list of SKUs printed whole, then by index (`skus[0]`, `skus[-1]`)
  - `len()` before and after two `append()` calls and one `remove()`
  - a `for` loop that prints every SKU
  - `in` to test whether a SKU exists, which gives `True` or `False`

## Advanced version: building lists from input

**Goal:** fill lists from what the user types, then report on them.

- `advanced1.py`:
  - an empty list and a `while True` loop that ends on `done` in any letter case (`.lower()`)
  - `append()` adds each product
  - `enumerate(products, start=1)` prints a numbered inventory
- `advanced2.py`:
  - two lists, `product_names` and `quantities`, kept in the same order
  - `in` rejects a duplicate name, and `continue` rejects a negative quantity
  - `len()` checks for an empty session and prints `No products entered.`
  - the report loops with `range(len(product_names))` and reads both lists at the same index
  - `sum(quantities)` gives the total units, and a counter lists the products below the reorder level of 10

## What improved from intermediate to advanced

- **Lists built from input:** the data comes from the user instead of being typed in the file.
- **Rules before storing:** duplicates and negative quantities are rejected before `append()`.
- **Reports:** the program counts, numbers and summarizes what it stored.

## What improved from version 1 to version 2

- **Intermediate:** from printing a list to indexing, adding, removing and searching it.
- **Advanced:** from a list of names to two lists with quantities, an empty-list check and a low-stock section.

## What I learned

- A list keeps its order, and indexes start at 0.
- `append()` changes the list itself and returns nothing.
- `remove()` stops the script when the item is missing, so check with `in` first when unsure.
- The list must be created before the loop, never inside it.
- `.lower()` makes `done`, `Done` and `DONE` equal, which closes the case issue from topic 05.
- (Add any mistake that really happened while running these files, then delete this line.)

## Known issues / next improvements

- [ ] In `advanced2.py`, the product and its quantity are linked only by position, so the two lists can fall out of step; dictionaries (topic 07) link them directly
- [ ] Duplicate names are case-sensitive, so `laptop` and `Laptop` both pass
- [ ] Wrong input such as `abc` as a quantity still crashes with `ValueError`; handled in topic 10
- [ ] In `advanced1.py`, an empty session prints `Inventory:` and nothing else
- [ ] The data disappears when the script ends; saving to a file comes in topic 09
- [ ] The reorder level of 10 in `advanced2.py` is a sample value