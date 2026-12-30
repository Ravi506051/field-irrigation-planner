# Field Irrigation Planner

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Agriculture-6B8E23)
![Approach](https://img.shields.io/badge/Approach-Rule%20Based-795548)

A transparent, explainable Python project that converts soil moisture, expected rainfall and crop stage into a reviewable irrigation recommendation.

## What this project demonstrates

- Designing explicit decision logic without a hidden ML model
- Input validation and domain-rule organization
- Stage-specific target values
- Rainfall adjustment and irrigation amount capping
- Human-readable explanations for every recommendation

## Example workflow

```text
Field reading
  |-- soil moisture
  |-- forecast rainfall
  `-- crop stage
        |
        v
Apply rain and stage rules
        |
        v
Project moisture + compare target
        |
        v
hold_and_recheck / consider_irrigation
```

## Supported stages

| Crop stage | Demo target moisture |
|---|---:|
| Establishment | 34% |
| Vegetative | 30% |
| Flowering | 36% |
| Maturity | 26% |

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Example output

```text
Field 1: soil_moisture_pct=24.0, forecast_rain_mm=0.0, crop_stage='vegetative'
consider_irrigation | demo amount: 6.3 mm
Projected moisture is below the demo target; review field conditions.
```

## Project structure

```text
field-irrigation-planner/
|-- main.py
|-- requirements.txt
`-- README.md
```

## Limitations

The embedded rules are illustrative and are not calibrated for a real crop, soil profile or climate. This project is for software demonstration and should not replace agronomic advice.
