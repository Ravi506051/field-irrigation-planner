"""A small rule-based irrigation planning demo with explicit reasons."""
from dataclasses import dataclass


@dataclass(frozen=True)
class FieldReading:
    soil_moisture_pct: float
    forecast_rain_mm: float
    crop_stage: str


def recommend(reading: FieldReading) -> dict[str, object]:
    if not 0 <= reading.soil_moisture_pct <= 100:
        raise ValueError("soil_moisture_pct must be between 0 and 100")
    if reading.forecast_rain_mm < 0:
        raise ValueError("forecast_rain_mm cannot be negative")
    stage = reading.crop_stage.casefold()
    if stage not in {"establishment", "vegetative", "flowering", "maturity"}:
        raise ValueError("unsupported crop_stage")
    target = {"establishment": 34, "vegetative": 30,
              "flowering": 36, "maturity": 26}[stage]
    effective_rain = min(reading.forecast_rain_mm, 12) * 0.65
    projected = max(0, reading.soil_moisture_pct - 1.2 + effective_rain)
    if projected >= target:
        action, amount = "hold_and_recheck", 0
        reason = "Projected moisture is at or above the demo target."
    else:
        deficit = target - projected
        amount = round(min(18, deficit * 0.7), 1)
        action = "consider_irrigation"
        reason = "Projected moisture is below the demo target; review field conditions."
    return {"action": action, "suggested_mm": amount,
            "projected_moisture_pct": round(projected, 1),
            "target_moisture_pct": target, "reason": reason}


def main() -> None:
    examples = [
        FieldReading(24, 0, "vegetative"),
        FieldReading(31, 9, "flowering"),
        FieldReading(28, 1, "maturity"),
    ]
    for idx, reading in enumerate(examples, start=1):
        result = recommend(reading)
        print(f"Field {idx}: {reading}")
        print(f"  {result['action']} | demo amount: {result['suggested_mm']} mm")
        print(f"  {result['reason']}\n")
    print("This rule demo is not calibrated for a specific soil, crop or climate.")


if __name__ == "__main__":
    main()
