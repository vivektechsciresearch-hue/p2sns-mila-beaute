# P2 SnS — Mila Beaute

Internal offline Android app (built with Python + Kivy/KivyMD) that lets
Sales Officers collect P2 (Secondary Sales & Closing Stock) data from
Super Stockists, replacing manual Excel entry.

This project currently ships with **dummy data** pre-loaded (3 Super
Stockists, 6 DBs, 8 products, and 2 sample entries) so you can run it
immediately and see how everything works before entering real data.

---

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

> Note: `buildozer` and `cython` (bottom of requirements.txt) are only
> needed later, when you're ready to package this into a real
> installable `.apk`. They are not required just to run/test on your PC.

## 2. Run the app on your PC (desktop testing)

```bash
python main.py
```

This opens a desktop window (sized like a phone screen) starting at the
Splash Screen, then the Dashboard with the 2 dummy entries already
loaded.

## 3. Run the tests

```bash
python -m unittest discover test
```

## 4. Package as a real Android APK (when ready)

This step requires a Linux machine (or WSL on Windows) with Buildozer
set up — it will NOT work directly from a plain Windows `D:\Project\APK`
folder. Rough steps once you're ready:

```bash
buildozer init          # creates buildozer.spec (only once)
# edit buildozer.spec: set title, package.name, package.domain,
# requirements = python3,kivy,kivymd,plyer,sqlite3
buildozer -v android debug
```

---

## Project Structure

```
APK/
├── main.py                # App entry point — run this
├── config.py               # All app-wide settings (paths, app name, theme)
├── requirements.txt
├── README.md
│
├── database/                # SQLite connection + table schema + dummy seed data
├── masters/                  # Dummy CSV starting data (SS / DB / Products / Prices)
├── models/                   # Database read/write functions, grouped by entity
├── services/                  # Business logic: validation, totals, CSV export, share, reset
├── screens/                   # One file per app screen (Splash, Dashboard, etc.)
├── widgets/                   # Reusable UI components (dropdown, grid, cards, dialogs)
├── utils/                     # Small helpers: constants, formatting, logging
├── exports/                   # Generated CSV files land in exports/csv/
├── future/                    # Placeholders for Scanner / Reports / ZIP export modules
└── test/                      # Unit tests
```

## How data flows (matches the spec's Entry Flow)

```
Dashboard → New Entry → Select Super Stockist → Select DB
          → Product Entry Grid → SAVE → back to Dashboard
```

- Picking **"Other (+)"** on any dropdown (Super Stockist, DB, Product)
  immediately saves the new value to the local SQLite database, so it
  appears in every dropdown from then on — no app update needed.
- **Duplicate SS + DB** combinations are blocked (`models/entry.py`).
- **Duplicate Product** rows and **non-numeric input** are blocked
  (`services/validation.py`).
- **Blank rows are ignored** on Save (`services/validation.py` /
  `widgets/product_table.py`).
- Every entry tracks **Created Date** (never changes) and
  **Last Modified Date** (updates on every Save). If a *Submitted*
  entry is edited again, its status automatically flips to
  *"Modified After Submission"* (`models/entry.py`).

## Removing the dummy data

Once you're ready to use this for real:
1. Delete `database/app.db` (it will be recreated empty).
2. Either clear out the sample rows in `masters/*.csv`, or just leave
   them — anything unused simply won't be selected by your Sales
   Officers.
3. In the app itself, use **🗑 Reset All Data** on the Dashboard to
   wipe all saved *entries* (this keeps your Super Stockist / DB /
   Product masters intact).

## Where to make common changes

| I want to...                                   | Edit this file                     |
|--------------------------------------------------|-------------------------------------|
| Change app name / version / colors               | `config.py`                         |
| Add/remove a column in the product grid            | `utils/constants.py` (`PRODUCT_GRID_COLUMNS`) + `widgets/product_table.py` |
| Change the CSV export columns                      | `utils/constants.py` (`CSV_COLUMNS`) + `services/csv_export.py` |
| Add a new screen                                    | Create `screens/your_screen.py`, add a `SCREEN_X` constant in `utils/constants.py`, register it in `main.py` |
| Change dummy starting data                           | `masters/*.csv` and/or `database/tables.py` (`seed_dummy_data`) |
| Change button colors/style                            | `widgets/buttons.py`                |
