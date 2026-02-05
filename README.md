# Tong Tin Calculator

A small Python application that computes totals for a "Tong Tin" scenario. The project contains a calculation function and a compact PyQt-based GUI.

## What this project contains

- `app.py` — the main module. It contains:
  - `D(x)`: helper converting input to `Decimal` safely.
  - `money(x: Decimal) -> Decimal`: quantizes a Decimal to 2 decimal places using round-half-up.
  - `tong_tin_calculation(amount, number_of_stay, number_of_gone, gone_rate)`: core calculation function. Returns a dict with: `amount`, `gone_rate`, `stay_total`, `gone_total`, `total`, and `net_total` (where `net_total` = `total - amount`).
  - A small PyQt GUI (PyQt6 preferred, PyQt5 fallback) that maps simple inputs to the calculation and displays results.

## Quick overview of the calculation

Inputs (from the GUI or programmatic call):
- `amount` — base amount per stay (numeric or Decimal-like)
- `number_of_stay` — integer count of stayers
- `number_of_gone` — integer count of gone persons
- `gone_rate` — the per-unit rate for gone persons (user-provided)

Outputs (returned dict):
- `amount` (Decimal)
- `gone_rate` (Decimal)
- `stay_total` (Decimal) = number_of_stay * amount
- `gone_total` (Decimal) = number_of_gone * gone_rate
- `total` (Decimal) = stay_total + gone_total
- `net_total` (Decimal) = total - amount

Example (programmatic):

```py
from decimal import Decimal
from app import tong_tin_calculation

result = tong_tin_calculation(amount=20, number_of_stay=21, number_of_gone=37, gone_rate=Decimal('17.4'))
print(result)
```

## Installation & setup

Recommended Python version
- Use Python 3.10 — 3.13. Some PyQt wheels for macOS/arm64 may not be available for the very newest Python versions; if you run into wheel/build issues consider using 3.11 or 3.12 or using Conda/miniforge.

Create a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
```

Install GUI dependency

The project supports PyQt6 first, with a PyQt5 fallback. Choose one to install:

- Preferred (PyQt6):

```bash
python3 -m pip install pyqt6
```

- Or PyQt5 (fallback):

```bash
python3 -m pip install pyqt5
```

Or install from the included `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
```

Note for macOS / Apple Silicon users
- If pip installation fails due to missing wheels, consider installing via Conda/Miniforge or using an earlier Python version. Conda generally provides prebuilt PyQt packages that work on macOS/arm64.

## Run the GUI

With the virtual environment activated and dependencies installed:

```bash
python3 app.py
```

This starts a small window titled "Tong Tin Calculator". Fields:
- Base Amount
- Number of Stay
- Number of Gone
- Gone Rate (single input; the per-person gone rate)

Buttons:
- Calculate — runs the calculation and updates the result labels.
- Clear — clears inputs and result labels.

Results shown in the GUI:
- Base Amount
- Gone Rate
- Stay Total
- Gone Total
- Total
- Total minus Base (net total)

## Run headless / programmatically

To use the calculation without the GUI (for scripts or tests), import the function:

```py
from app import tong_tin_calculation
res = tong_tin_calculation(amount=20, number_of_stay=21, number_of_gone=37, gone_rate=17.4)
print(res)
```

## Troubleshooting

- `ModuleNotFoundError: No module named 'PyQt6'` or `PyQt5` — install the corresponding package using pip (see installation section). If building from source fails on macOS/arm64, use Conda/Miniforge or a compatible Python version.
- If the GUI window looks clipped or widgets overlap:
  - Try resizing the window after it opens (if you made it resizable), or
  - Adjust the size in `app.py` (the `setFixedSize(...)` call) or remove it to allow dynamic layout.
- If you only need the calculation function you can import `tong_tin_calculation` directly as shown above — this avoids GUI dependency entirely.

## Project notes & next steps

- The app uses `decimal.Decimal` for currency-safe arithmetic.
- The GUI is intentionally small and simple. If you want:
  - Input validation while typing, keyboard shortcuts, or
  - Export of results to CSV, or
  - A web version (Flask/FastAPI) — I can add any of these.

## License

This project is provided as-is. Add your preferred license if you plan to distribute it.
