# PhonePhinder — Phone Number Intelligence Tool

An interactive Python application for **cleaning, validating, and searching a database of
phone numbers**. It pulls records from a **SQLite** database, normalizes and validates each
number against North American Numbering Plan (NANP) rules, then lets you query the dataset
by full number, area code, exchange, or customer name.

Ships with a **1,000-record synthetic** SQLite dataset.

---

## What it does

- **Reads** customer + phone records from a SQLite database (`sqlite3`)
- **Cleans & validates** every number with regex, enforcing real NANP rules:
  - strips all non-digits, keeps only 10-digit numbers
  - rejects numbers whose area code or exchange starts with 0 or 1 (invalid)
  - filters out `555` fictional exchange numbers
- **Searches** the cleaned dataset four ways via an interactive menu:
  | Option | Lookup |
  |--------|--------|
  | `F` | full 10-digit number |
  | `A` | area code (first 3 digits) |
  | `E` | exchange (middle 3 digits) |
  | `C` | customer name |

## Usage

```bash
python3 index.py
```
```
Total Nums in original list: 1000
Valid Customer 812
Total Valid Nums: 812

Please choose from the following options:
(F) Search for full phone number
(A) Search for area code
(E) Search for exchange
(C) Search for Customer
(X) Exit
```

## Structure

- **`phonephinder.py`** — the library: cleaning/validation + the four search functions
- **`index.py`** — the driver: SQLite access + interactive menu loop
- **`phonenumberinfo.sqlite`** — synthetic 1,000-row dataset (generated fake customers)

> All records in the bundled database are **synthetic/fabricated** sample data used for the
> assignment — no real people's information is included.

## What it demonstrates

`Python` · `SQLite` / `sqlite3` · data cleaning & validation · **regex** · NANP phone-number
rules · separation of library vs. driver code · interactive CLI design

---

*Part of my B.S. in Cybersecurity coursework at Purdue University Indianapolis.*
