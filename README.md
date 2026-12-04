<p align="center">
  <img src="docs/images/banner.png" alt="Python Functions & Strings banner" width="100%">
</p>

<h1 align="center">Python Functions, Strings, Lists & Tuples</h1>
<p align="center"><b>PSEB DEPLOY: Python, Django & AI Bootcamp · Week 2 – Class 1</b><br>
Lab assessment: refactor into functions · write <code>pytest</code> tests · normal + boundary + invalid cases</p>

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20Preview-16a34a?style=for-the-badge&logo=githubpages&logoColor=white)](https://laiba-shehbaz.github.io/python-function-and-strings/preview.html)

---

## Table of contents
1. [Assessment checklist and status](#1-assessment-checklist-and-status)
2. [Repository structure](#2-repository-structure)
3. [Quick start](#3-quick-start)
4. [Methodology](#4-methodology)
5. [Key concepts](#5-key-concepts)
6. [Practice challenges: where each one lives](#6-practice-challenges-where-each-one-lives)
7. [Testing strategy](#7-testing-strategy)
8. [Results](#8-results)
9. [Design decisions and edge cases](#9-design-decisions-and-edge-cases)
10. [GitHub submission](#10-github-submission)
11. [Key takeaways](#11-key-takeaways)
12. [References](#12-references)

---

## 1. Assessment checklist and status

<p align="center"><img src="docs/images/workflow.png" alt="Lab checklist workflow" width="90%"></p>

| # | Lab checklist item | What was done | Status |
|---|---|---|---|
| 1 | **Move logic into functions** | `01` and `02` demo code moved into `main()` plus small pure helpers that *return* values. All 19 README practice challenges implemented as functions in `03_practice_challenges.py`. | Done |
| 2 | **Create `test_*.py`** | Three test modules in `tests/`, one per source file. | Done |
| 3 | **Normal + boundary + invalid** | Every function has all three categories (see [coverage matrix](#coverage-matrix)). | Done |
| 4 | **`pytest -v` all green, push to GitHub** | Suite is written and passes in my sandbox (see the note below). **You must run `pytest -v` on your machine and `git push`**, because I cannot do either from here. | **Needs you** |

> **Honest verification note.** The sandbox where this project was prepared had no network access, so the real `pytest` package could not be installed and the official `pytest -v` output is **not** included. Instead I ran the suite with a small stand-in runner (it implements only `parametrize`, `raises`, `approx` and `capsys`, which are the only pytest features the tests use). It reported **297 passed, 0 failed**. I also injected 3 deliberate bugs and the suite caught all of them (4 failing items), so the tests are not vacuous. Please run the real command in [Quick start](#3-quick-start) before submitting and, if you like, paste its output into [section 8](#8-results).

---

## 2. Repository structure

```text
python-functions-and-strings/
├── README.md                          ← this report
├── 01_functions_fundamentals.py       ← lecture file, refactored (main() + pure helpers)
├── 02_strings_lists_tuples.py         ← lecture file, refactored (helpers + main())
├── 03_practice_challenges.py          ← NEW: all 19 student challenges as functions
├── tests/
│   ├── helpers.py                     ← load_module(): imports files whose names start with a digit
│   ├── test_functions_fundamentals.py ← tests for 01
│   ├── test_strings_lists_tuples.py   ← tests for 02
│   └── test_practice_challenges.py    ← tests for 03
├── docs/
│   ├── generate_assets.py             ← rebuilds every figure from data
│   ├── test_inventory.json            ← test counts per module/category
│   ├── test_results.json              ← one record per executed test item
│   └── images/                        ← banner, diagrams, charts
├── pytest.ini                         ← test path + import path
├── requirements.txt                   ← pytest
├── requirements-dev.txt               ← + matplotlib (only for regenerating figures)
└── .gitignore
```

<p align="center"><img src="docs/images/architecture.png" alt="Project architecture" width="90%"></p>

---

## 3. Quick start

```bash
# 1. Get the code
git clone <your-repository-url> && cd python-functions-and-strings

# 2. (optional) virtual environment
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 3. Install pytest
pip install -r requirements.txt

# 4. Run the lecture programs
python 01_functions_fundamentals.py
python 02_strings_lists_tuples.py
python 03_practice_challenges.py

# 5. Run the tests (checklist item 4)
pytest -v
```

Requires **Python 3.9+** (the code uses built-in generics such as `list[str]`). Developed on Python 3.12.

---

## 4. Methodology

1. **Read and run the provided files** to capture their exact output as a baseline.
2. **Refactor without changing behaviour.** Demo code that lived at module level (`01`) or inline in `main()` (`02`) was split into functions that **return** values. The `print()` wrappers still exist but delegate to the pure functions (`greet_student` → `build_greeting`). I confirmed that `01` and `02` print the same output as before the refactor.
3. **Implement the 19 practice challenges** from the original README in `03_practice_challenges.py`. Each is a pure function with validation: no `input()` or `print()` inside the logic, so it is testable.
4. **Write tests per function in three categories**: *normal* (typical use), *boundary* (edges: 0, empty, exact thresholds, first/last index) and *invalid* (wrong value → `ValueError`/`IndexError`, wrong type → `TypeError`).
5. **Verify the tests can fail** by mutation checking (see [Results](#8-results)).
6. **Document** with diagrams generated from the real test data by `docs/generate_assets.py`.

### Return versus print, the reason refactoring enables testing

<p align="center"><img src="docs/images/print_vs_return.png" alt="print vs return" width="85%"></p>

A function that only `print()`s hands back `None`, so a test cannot `assert` on its result (it needs `capsys`). A function that `return`s a value can be reused, composed and asserted directly. That is why logic was moved into returning functions.

---

## 5. Key concepts

### Functions
Functions organise code into reusable blocks. Parameters receive information; `return` sends a result back.

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

| `print()` | `return` |
|---|---|
| Displays information on the screen | Sends a value back to the caller |
| Useful for messages and output | Useful when a result must be stored, reused, or tested |

Also covered: default arguments, local vs global scope, `*args` (any number of positional values), `**kwargs` (any number of keyword values), and single-responsibility design (`calculate_student_bill` computes, `display_student_bill` shows).

### Strings, lists, tuples

| Type | Ordered | Mutable | Typical use | Key operations |
|---|:-:|:-:|---|---|
| `str` | yes | no | text | indexing, slicing, `strip`, `lower`, `split`, `join`, f-strings |
| `list` | yes | **yes** | collections that change | `append`, `insert`, `remove`, `pop`, comprehensions |
| `tuple` | yes | no | fixed records | indexing, unpacking, one-item tuple needs a trailing comma |

Strings are immutable, so "changing" a string means building a new one (`"X" + city[1:]`). Tuples are immutable for the same reason: item assignment raises `TypeError`.

---

## 6. Practice challenges: where each one lives

| ID | Challenge (from the original README) | Function | File |
|---|---|---|---|
| F1 | Area of a rectangle | `rectangle_area` | `03` |
| F2 | Percentage out of 1100 marks | `percentage_out_of_1100` (also `calculate_percentage` in `01`) | `03` / `01` |
| F3 | Shopping bill with 10 % discount | `shopping_bill_with_discount` (also `apply_canteen_discount` in `01`) | `03` / `01` |
| F4 | Multiple expenses with `*args` | `summarize_expenses` (also `calculate_total_expenses` in `01`) | `03` / `01` |
| F5 | Student profile with `**kwargs` | `build_student_profile` (also `format_student_profile` in `01`) | `03` / `01` |
| S1 | Full name, remove unnecessary spaces | `clean_full_name` | `03` |
| S2 | Email to lowercase | `to_lowercase_email` (also `clean_email` in `02`) | `03` / `02` |
| S3 | First four characters | `first_n_characters` | `03` |
| S4 | Reverse a name with slicing | `reverse_text` | `03` |
| S5 | Format `+92 300 1234567` | `format_pk_phone` (also `clean_phone_number` in `02`) | `03` / `02` |
| L1 | List of five student names | `create_student_list` | `03` |
| L2 | Add, update, remove names | `add_name`, `update_name`, `remove_name` | `03` |
| L3 | Five marks → average | `calculate_average` (also in `02`) | `03` / `02` |
| L4 | Marks ≥ 80 | `marks_at_least` (also `filter_at_least` in `02`) | `03` / `02` |
| T1 | Tuple with student information | `create_student_tuple` | `03` |
| T2 | Access by index | `get_tuple_value` | `03` |
| T3 | Unpack into variables | `unpack_student` | `03` |
| T4 | Why a tuple cannot be modified | `try_modify_tuple` (returns Python's actual `TypeError` message) | `03` |
| T5 | List of tuples | `add_student_record` | `03` |

Phone-number validation (S5) is the most intricate function, so its logic is shown as a flowchart:

<p align="center"><img src="docs/images/phone_flowchart.png" alt="Phone validation flowchart" width="85%"></p>

Equivalent Mermaid version (renders natively on GitHub):

```mermaid
flowchart TD
    A[raw text] --> B[keep digits only]
    B --> C{starts with 0092?}
    C -- yes --> D[drop first 2 digits]
    C -- no --> E
    D --> E{92 + 12 digits?}
    E -- yes --> F[local = digits 2:]
    E -- no --> G{03 + 11 digits?}
    G -- yes --> H[local = digits 1:]
    G -- no --> X[ValueError]
    F --> I{10 digits and starts with 3?}
    H --> I
    I -- yes --> OK["return +92 300 1234567"]
    I -- no --> X
```

---

## 7. Testing strategy

Every function is exercised with three kinds of input:

| Category | Question it answers | Examples in this project |
|---|---|---|
| **Normal** | Does it work for typical input? | `calculate_percentage(950)` ≈ 86.36 · `reverse_text("abc") == "cba"` |
| **Boundary** | Does it work at the edges? | marks `0` and `1100` · grade at exactly `80`, `79.99` · empty list/string · first and last (negative) index |
| **Invalid** | Does it fail *safely and clearly*? | marks `-1` / `1101` → `ValueError` · `"950"` instead of a number → `TypeError` · index out of range → `IndexError` |

Techniques used: `@pytest.mark.parametrize` (many cases, one test body), `pytest.raises` (expected errors), `pytest.approx` (floating point), `capsys` (verify what `print()` shows), and a loader helper so digit-prefixed filenames can be imported.

Test names end in `_normal`, `_boundary` or `_invalid` so the category is visible in `pytest -v` output.

### Coverage matrix

<p align="center"><img src="docs/images/challenge_coverage.png" alt="Challenge coverage matrix" width="75%"></p>

All 19 challenge functions have at least one normal, one boundary and one invalid test function.

---

## 8. Results

### Test inventory (counted from the executed run)

<p align="center"><img src="docs/images/test_distribution.png" alt="Test distribution" width="95%"></p>

| Test module | Targets | Test items | Normal | Boundary | Invalid | Other behaviour |
|---|---|--:|--:|--:|--:|--:|
| `test_functions_fundamentals.py` | `01_functions_fundamentals.py` | 67 | 14 | 18 | 26 | 9 |
| `test_strings_lists_tuples.py` | `02_strings_lists_tuples.py` | 65 | 15 | 27 | 21 | 2 |
| `test_practice_challenges.py` | `03_practice_challenges.py` | 165 | 28 | 41 | 92 | 4 |
| **Total** | | **297** | **57** | **86** | **139** | **15** |

*"Test items" = what `pytest -v` prints as one line each (a parametrized test counts once per case). "Other behaviour" = `print` output via `capsys`, scope, immutability concepts and end-to-end `main()` runs.*

### Execution result (sandbox stand-in runner)

```text
297 passed, 0 failed
```

### Mutation check (do the tests really detect bugs?)

Three bugs were injected into a throw-away copy of the project:

| Injected bug | Caught by |
|---|---|
| `get_grade`: `>= 80` changed to `> 80` | `test_get_grade_boundary[80-'A-1']` |
| `filter_at_least`: `>=` changed to `>` | `test_filter_at_least_boundary[[80]-80-[80]]` |
| `first_n_characters`: `[:count]` changed to `[:count+1]` | `test_first_n_characters_normal`, `..._boundary['abcd'-0-'']` |

Result with bugs: **293 passed, 4 failed**. All three bugs were detected. The clean project was restored afterwards.

### Your `pytest -v` output (to complete)

> Run `pytest -v` locally and paste the final summary line here, e.g. `=== N passed in X.XXs ===`. It should show the same 297 items and no failures.

---

## 9. Design decisions and edge cases

| Decision | Reason |
|---|---|
| Functions return **new** lists instead of mutating inputs (`add_name`, `update_name`, …) | No hidden side effects; tests can verify the original is untouched. |
| `bool` is rejected where a number is expected | `True` is an `int` in Python, so `rectangle_area(True, 5)` would silently compute 5. |
| `ValueError` for bad **values**, `TypeError` for bad **types**, `IndexError` for bad **positions** | Mirrors Python's own conventions; callers can catch precisely. |
| Float results compared with `pytest.approx` | `86.3636…` cannot be compared with `==` safely. |
| Original lecture behaviour preserved | Output of `01` and `02` is unchanged by the refactor. |
| Small hardening of existing code | `clean_email`, `clean_user_input`, `clean_phone_number` now raise `TypeError` for non-strings; `build_greeting`, `format_student_profile`, `format_student_bill` validate their inputs. |

Edge cases deliberately covered: empty basket / no expenses, `0` and `1100` marks, grade thresholds `49.99/50/59.99/60/…`, `0092…` and `+92…` phone prefixes, 10- and 12-digit phone numbers, duplicate student names, negative list/tuple indexes, one-item tuples and empty tuples.

---

## 10. GitHub submission

```bash
git add .
git commit -m "Refactor into functions, add pytest suite (normal/boundary/invalid)"
git push origin main
```

Then submit your repository URL. Before pushing: run `pytest -v` and confirm everything is green.

---

## 11. Key takeaways

- **Functions** make code reusable, organised and testable. Prefer `return` over `print` for logic.
- **Strings** are immutable text; transform them by building new strings.
- **Lists** are ordered and mutable; **tuples** are ordered and fixed.
- **Tests** that cover *normal*, *boundary* and *invalid* input give real confidence, and a mutation check proves they can fail.

These fundamentals prepare students for Python OOP, Django, REST APIs and AI-powered applications.

---

**Author:** Laiba Shehbaz 
