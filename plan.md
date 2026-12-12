# Course plan: Python for beginners

What an entry-level student should master, and where the course has already covered it.

**Status**

- ✅ covered: used in class code, with a clear example to go back to
- 🟡 touched: appears once or twice, only in tests, or only in an exercise solution; worth revisiting
- ❌ blind spot: does not appear in the code yet

The status is based only on the code in this repository (as of 12 Dec 2026). Things shown on the board or in `sandbox` are not counted.

## Blind spots, most important first

1. **Dictionaries**: the biggest gap. `User(**user_data)` already relies on them.
2. **`while` loops**, together with `continue`
3. **`input()` and type conversion** (`int("12")`): needed for any interactive program
4. **`elif`, `or`, `not`**
5. **`try` / `except`**: `raise` was shown, catching was not
6. **`None`**: what a function returns when it does not `return`
7. **Slicing strings and lists**: only `[:n]` was used, once
8. **Methods in your own classes**: so far classes only store data
9. **Nested lists** (a table, a game board)
10. **Plain text files**: so far only JSON

## 1. Values, variables and operators

| Topic | Status | Where |
|---|---|---|
| Variables, `print`, comments | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py), [oct_31/listy.py](src/python_2026/oct_31/listy.py) |
| `int`, `float`, `str`, `type()` | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py) |
| Arithmetic `+ - * / **` | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py), [oct_31/random_numbers.py](src/python_2026/oct_31/random_numbers.py) |
| Integer division `//` and remainder `%` | ✅ | [nov_7/packages.py](src/python_2026/nov_7/packages.py), [nov_14/cups_and_pearls.py](src/python_2026/nov_14/cups_and_pearls.py) |
| Updating a variable: `+=` | ✅ | [oct_31/func_1.py](src/python_2026/oct_31/func_1.py), [oct_31/random_numbers.py](src/python_2026/oct_31/random_numbers.py) |
| Comparisons `== != < <= > >=` | ✅ | [nov_14/coins.py](src/python_2026/nov_14/coins.py), [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| `bool`, `True` / `False` | ✅ | [oct_31/list_2.py](src/python_2026/oct_31/list_2.py), [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| `and` | ✅ | [oct_31/napisy.py](src/python_2026/oct_31/napisy.py), [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| `or`, `not` | ❌ | only `not in` was used, in [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| Converting types: `int()`, `float()`, `str()` | ❌ | |
| Reading from the user: `input()` | ❌ | |
| `None`, and `is None` | ❌ | `-> None` appears only as a type hint |
| `float` inaccuracy (`0.1 + 0.2 != 0.3`), `round()` | ❌ | |

## 2. Conditions and loops

| Topic | Status | Where |
|---|---|---|
| `if` / `else` | ✅ | [nov_7/packages.py](src/python_2026/nov_7/packages.py), [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| `elif` | ❌ | |
| `for` with `range()` | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py), [oct_31/list_2.py](src/python_2026/oct_31/list_2.py) |
| `for` over a list or string | ✅ | [nov_14/coins.py](src/python_2026/nov_14/coins.py), [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| Nested loops | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py) (multiplication table), [oct_31/wooden_rods.py](src/python_2026/oct_31/wooden_rods.py) (all pairs) |
| `break` | 🟡 | [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| `continue` | ❌ | |
| `while` | ❌ | |
| `enumerate()` | 🟡 | [nov_14/a.py](src/python_2026/nov_14/a.py) |
| `zip()` | ❌ | the separate `names` and `age` lists in [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py) are a ready example |

## 3. Strings

| Topic | Status | Where |
|---|---|---|
| f-strings | ✅ | [oct_31/p1.py](src/python_2026/oct_31/p1.py) |
| Formatting numbers and columns (`:.2f`, `:<20`) | ✅ | [oct_31/random_numbers.py](src/python_2026/oct_31/random_numbers.py), [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py) |
| `count`, `replace`, `strip`, `split` | ✅ | [oct_31/string_operations.py](src/python_2026/oct_31/string_operations.py), [oct_31/beautiful_necklace.py](src/python_2026/oct_31/beautiful_necklace.py) |
| Substring check: `'abc' in s` | ✅ | [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| Indexing: `s[0]`, `s[-1]` | 🟡 | [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| Slicing: `s[1:4]`, `s[::-1]` | ❌ | |
| `join` | 🟡 | only in tests: [oct_31/test_necklace.py](src/python_2026/oct_31/test_necklace.py) |
| `lower`, `upper`, `startswith`, `endswith` | 🟡 | `upper` in [oct_31/napisy.py](src/python_2026/oct_31/napisy.py); `startswith` and `endswith` only in a comment there |
| Strings cannot be modified (immutability) | ❌ | |

## 4. Lists and tuples

| Topic | Status | Where |
|---|---|---|
| Creating, reading and changing elements | ✅ | [oct_31/listy.py](src/python_2026/oct_31/listy.py) |
| `append`, `len`, `in` | ✅ | [oct_31/list_2.py](src/python_2026/oct_31/list_2.py), [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| Building a result list in a loop | ✅ | [nov_14/cups_equalize.py](src/python_2026/nov_14/cups_equalize.py), [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py) |
| `sum`, `min`, `max` | ✅ | [nov_7/ski_jump.py](src/python_2026/nov_7/ski_jump.py), [nov_14/cups_and_pearls.py](src/python_2026/nov_14/cups_and_pearls.py), [nov_7/packages.py](src/python_2026/nov_7/packages.py) |
| `sort()` and `sorted()` | ✅ | [nov_7/ski_jump.py](src/python_2026/nov_7/ski_jump.py), [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py) |
| Sorting by a chosen field: `key=lambda ...` | ✅ | [nov_21/wifi.py](src/python_2026/nov_21/wifi.py), [nov_21/read_write_files.py](src/python_2026/nov_21/read_write_files.py) |
| Slicing: `xs[:n]`, `xs[1:-1]` | 🟡 | `[:n]` in [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| `remove`, `pop`, `insert` | 🟡 | `remove` in a test helper in [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| Copying a list, and two names for one list | 🟡 | `copy()` in a test in [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| Nested lists | ❌ | |
| List comprehension | 🟡 | [nov_21/read_write_files.py](src/python_2026/nov_21/read_write_files.py), [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Tuples | 🟡 | returned from a function in [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Unpacking: `a, b = foo()` | ❌ | `foo()` in [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) is a ready example, but uses `gg[0]`, `gg[1]` |

## 5. Dictionaries and sets

| Topic | Status | Where |
|---|---|---|
| Creating a dictionary, reading and writing by key | ❌ | |
| `in`, `get()` (missing keys) | ❌ | |
| Looping with `.items()` | ❌ | |
| Counting and grouping with a dictionary | ❌ | |
| Sets: unique values, fast `in` | ❌ | `licences` in [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) is a list that could become a set |

## 6. Functions

| Topic | Status | Where |
|---|---|---|
| `def`, parameters, `return` | ✅ | [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| Type hints | ✅ | [oct_31/func_1.py](src/python_2026/oct_31/func_1.py), [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| Default and named arguments | ✅ | [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| Splitting a problem into functions | ✅ | [nov_7/packages.py](src/python_2026/nov_7/packages.py), [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| Early `return` | ✅ | [oct_31/beautiful_necklace.py](src/python_2026/oct_31/beautiful_necklace.py), [nov_14/coins.py](src/python_2026/nov_14/coins.py) |
| Local and global variables | 🟡 | [nov_7/hello.py](src/python_2026/nov_7/hello.py) |
| Returning several values | 🟡 | [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Docstrings | 🟡 | [nov_7/ski_jump.py](src/python_2026/nov_7/ski_jump.py), [oct_31/wooden_rods.py](src/python_2026/oct_31/wooden_rods.py) (exercise solutions) |
| `lambda` | 🟡 | only as a sort key: [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Functions that modify a list they receive | 🟡 | [nov_14/coins.py](src/python_2026/nov_14/coins.py) tests that the input is *not* modified |

## 7. Errors, tests and debugging

| Topic | Status | Where |
|---|---|---|
| `assert` and simple tests | ✅ | [nov_14/cups_and_pearls.py](src/python_2026/nov_14/cups_and_pearls.py), [oct_31/napisy.py](src/python_2026/oct_31/napisy.py) |
| Parametrized tests | 🟡 | [nov_14/coins.py](src/python_2026/nov_14/coins.py), [oct_31/test_necklace.py](src/python_2026/oct_31/test_necklace.py) |
| `raise` | 🟡 | [nov_14/cups_equalize.py](src/python_2026/nov_14/cups_equalize.py) |
| `try` / `except` | ❌ | |
| Testing that an error is raised: `pytest.raises` | ❌ | the `raise` in [nov_14/cups_equalize.py](src/python_2026/nov_14/cups_equalize.py) has no test |
| Printing variables to debug: `f'{x=}'` | 🟡 | [oct_31/beautiful_necklace.py](src/python_2026/oct_31/beautiful_necklace.py), [oct_31/random_numbers.py](src/python_2026/oct_31/random_numbers.py) |
| Reading a traceback, using the debugger | ❌ | |

## 8. Classes

| Topic | Status | Where |
|---|---|---|
| `@dataclass`: fields, creating objects, reading fields | ✅ | [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py) |
| Lists of objects: filtering and sorting | ✅ | [nov_21/using_dataclasses.py](src/python_2026/nov_21/using_dataclasses.py), [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Methods and `self` | ❌ | |
| Ordinary class with `__init__` | ❌ | |

## 9. Files and modules

| Topic | Status | Where |
|---|---|---|
| `import`, `from ... import` | ✅ | [oct_31/angle.py](src/python_2026/oct_31/angle.py), [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| `if __name__ == '__main__'` | ✅ | [oct_31/func_1.py](src/python_2026/oct_31/func_1.py), [nov_7/packages.py](src/python_2026/nov_7/packages.py) |
| `random`: `randint`, `seed` | ✅ | [oct_31/random_numbers.py](src/python_2026/oct_31/random_numbers.py), [oct_31/func_1.py](src/python_2026/oct_31/func_1.py) |
| `with open(...)`, reading and writing JSON | ✅ | [nov_21/read_write_files.py](src/python_2026/nov_21/read_write_files.py), [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) |
| Importing your own module | 🟡 | only in a test: [oct_31/test_necklace.py](src/python_2026/oct_31/test_necklace.py) |
| Text files, line by line | ❌ | |
| File paths, `encoding="utf-8"` | ❌ | [nov_21/wifi.py](src/python_2026/nov_21/wifi.py) only runs from its own folder |
| Installing and using an external package | 🟡 | only `pytest` |

## Nice to have, after the rest

`datetime`, CSV files, `any()` / `all()`, recursion, `match`, inheritance, generators, a chart with `matplotlib`.

## Suggested order for the next sessions

1. **Dictionaries and sets**: count clients and sum traffic per network in `wifi_usage.json`; find duplicate licence plates with a set.
2. **`while`, `input()`, conversions, `elif`, `try` / `except`**: a "guess the number" game that survives wrong input.
3. **Slicing, unpacking, nested lists**: palindromes, then a tic-tac-toe board.
4. **Methods and classes**: give `WiFiUsage` a `total_bytes()` method, then write a small bank account class.
5. **Text files and a mini project** that combines everything.
