# Field Irrigation Planner

A transparent rule-based demo that turns soil moisture, expected rain and crop stage into a simple review suggestion.

**Stack:** Python ? decision rules ? agriculture

## Features

- Validates input ranges and crop-stage names.
- Uses stage-specific demo target values.
- Discounts forecast rainfall and caps the suggested amount.
- Returns the action together with a plain-language reason.

## Method

The planner estimates a simple projected moisture value, compares it with an illustrative stage target and emits either `hold_and_recheck` or `consider_irrigation`.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Data

Three example readings are embedded in `main.py`; the rules and numbers are illustrative.

## Limitations

This is not calibrated for any crop, soil, sensor or local climate. Treat it as a software demonstration, not agronomic advice.

## Repository layout

```text
.
??? main.py
??? requirements.txt
??? LICENSE
??? README.md
```
