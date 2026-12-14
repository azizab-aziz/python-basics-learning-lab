# 05 — Loops

Repeat work without repeating code. Theme: the **Warehouse Management Learning Lab**.

## Files

| File | Level | What it is |
|---|---|---|
| `intermediate1.py` | Intermediate | Prints 1 to 5, then a multiplication table of 5 |
| `intermediate2.py` | Intermediate | Locations, pallet receiving total and order picking with `for` loops |
| `advanced1.py` | Advanced | Repeats a price and quantity calculation until the user types `-1` |
| `advanced2.py` | Advanced | Receiving session with validation, running totals and a summary |

The number is the order each version was built: 1 is the simpler version of the level, 2 is the fuller one.

## Choosing the loop

| Situation | Use | Example |
|---|---|---|
| I know how many times | `for` + `range()` | `for pallet in range(1, 6):` |
| I repeat until something happens | `while` | `while True:` |
| I want to leave the loop now | `break` | stop when the user types `done` |
| I want to skip to the next round | `continue` | reject an invalid line and ask again |

## Reading `range()`

| Code | Gives | Why |
|---|---|---|
| `range(1, 6)` | 1, 2, 3, 4, 5 | It stops **before** the end value |
| `range(1, 7)` | 1 to 6 | Six locations, A-01 to A-06 |
| `range(1, 7, 2)` | 1, 3, 5 | The third value is the step |

## Accumulators

An accumulator is a variable created **before** the loop and updated **inside** it.

| Code | Meaning |
|---|---|
| `total_units += pallet_size` | Add to the running total |
| `stock -= pick_size` | Subtract from the stock |
| `lines += 1` | Count how many times something happened |

If the accumulator is created inside the loop, it restarts at every round and the total is wrong.

## Intermediate version: counting and adding

**Goal:** repeat a known number of times and keep a running total.

- `intermediate1.py`:
  - `for number in range(1, 6)` prints 1 to 5
  - `for number in range(1, 11)` prints a multiplication table with an f-string
- `intermediate2.py`:
  - locations `A-01` to `A-06` with `range(1, 7)`
  - odd locations `A-01`, `A-03`, `A-05` with a step of 2
  - five pallets of 24 units added to `total_units` with `+=`
  - four orders of 3 units taken from `stock` with `-=`

## Advanced version: repeating until the user stops

**Goal:** keep asking until the user is done, and report what happened.

- `advanced1.py`: `while True`, the price `-1` triggers `break`, and every other price asks for a quantity and prints a total with `:.2f`
- `advanced2.py`:
  - `while True` asks for a SKU, and the word `done` triggers `break`
  - `if quantity <= 0 or price < 0` rejects an invalid line, and `continue` asks again
  - three accumulators (`lines`, `total_units`, `total_value`) are created before the loop
  - a summary after the loop prints lines, units and total value in TND

## What improved from intermediate to advanced

- **Unknown repetition:** `while` runs until the user decides to stop, where `for` runs a fixed number of times.
- **User input inside the loop:** each round collects new data.
- **Control:** `break` and `continue` decide when to leave the loop and when to skip a round.

## What improved from version 1 to version 2

- **Intermediate:** from a plain number table to warehouse data with a step value and running totals.
- **Advanced:** from one total per round to totals across the whole session, invalid lines rejected, and a summary at the end.

## What I learned

- `range(1, 6)` stops before 6, so the last number is 5.
- A loop body is indented, and a missing indent is an `IndentationError`.
- A running total is created before the loop, never inside it.
- `while True` needs a `break`, or the script never stops. **Ctrl+C** stops it.
- `break` leaves the whole loop and `continue` only skips the current round.
- (Add any mistake that really happened while running these files, then delete this line.)

## Known issues / next improvements

- [ ] Wrong input such as `abc` still crashes with `ValueError`; handled in topic 10 with error handling
- [ ] In `advanced2.py`, `done` is case-sensitive, so `Done` is treated as a SKU
- [ ] In `advanced1.py`, any negative price other than `-1` is accepted, and so is a negative quantity
- [ ] The pallet size (24) and pick size (3) in `intermediate2.py` are sample values
- [ ] The session in `advanced2.py` is lost when the script ends; saving it to a file comes in topic 09
- [ ] Lines are not stored, so none can be listed or corrected afterwards; lists (topic 06) fix this