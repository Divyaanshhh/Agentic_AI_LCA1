"""AgriSense Field Advisor - a small, transparent Agentic AI course prototype.

The default adapters return DEMONSTRATION data. They do not call live weather,
IoT, LLM, market-price, or SMS services. Replace the adapters before production.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class FarmProfile:
    farm_id: str = "DEMO_FARM_01"
    farmer_name: str = "Demo Farmer"
    location: str = "Meerut, Uttar Pradesh"
    soil_type: str = "Alluvial Loam"
    crop: str = "Wheat (HD-2967)"
    days_after_sowing: int = 21
    past_interventions: list[str] = field(
        default_factory=lambda: ["Basal NPK applied at sowing"]
    )
    moisture_threshold_pct: float = 30.0
    rain_hold_threshold_pct: float = 20.0


@dataclass
class SessionEvent:
    timestamp: str
    event: str


class MemoryModule:
    """Maintains a demo farm profile and short-term session history."""

    def __init__(self, profile: FarmProfile | None = None) -> None:
        self.long_term_profile = profile or FarmProfile()
        self.short_term_context: list[SessionEvent] = []

    def retrieve_profile(self) -> FarmProfile:
        return self.long_term_profile

    def remember(self, event: str) -> None:
        self.short_term_context.append(
            SessionEvent(
                timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                event=event,
            )
        )


class DemoToolKit:
    """Deterministic stand-ins for external services; clearly marked as simulated."""

    @staticmethod
    def read_soil_sensor(sensor_id: str, moisture_pct: float) -> dict[str, Any]:
        return {
            "source": "SIMULATED_IOT_READING",
            "sensor_id": sensor_id,
            "moisture_pct": moisture_pct,
            "soil_ph": 7.2,
        }

    @staticmethod
    def get_weather_forecast(
        location: str, rain_probability_pct: float, max_temperature_c: float
    ) -> dict[str, Any]:
        return {
            "source": "SIMULATED_WEATHER_FORECAST",
            "location": location,
            "max_temperature_c": max_temperature_c,
            "rain_probability_pct": rain_probability_pct,
            "forecast_horizon_days": 5,
        }


class AgriSenseAgent:
    """Runs a simple Sense -> Plan -> Validate -> Advise -> Reflect workflow."""

    def __init__(
        self,
        profile: FarmProfile | None = None,
        moisture_pct: float = 21.5,
        rain_probability_pct: float = 0.0,
        max_temperature_c: float = 28.0,
    ) -> None:
        self.memory = MemoryModule(profile)
        self.tools = DemoToolKit()
        self.moisture_pct = moisture_pct
        self.rain_probability_pct = rain_probability_pct
        self.max_temperature_c = max_temperature_c

    @staticmethod
    def _crop_stage(crop: str, days_after_sowing: int) -> str:
        if "wheat" in crop.lower() and 18 <= days_after_sowing <= 25:
            return f"Crown Root Initiation (approximately {days_after_sowing} DAS)"
        return f"Stage requires crop-calendar verification ({days_after_sowing} DAS)"

    def plan_tasks(self, user_query: str) -> list[str]:
        return [
            "Load the stored farm profile and crop age.",
            "Read the demonstration soil-moisture sensor value.",
            "Retrieve the demonstration five-day weather forecast.",
            "Apply moisture and rainfall guardrails.",
            "Prepare a structured advisory and record the session event.",
        ]

    def reason_and_act(self, user_query: str) -> dict[str, Any]:
        profile = self.memory.retrieve_profile()
        self.memory.remember(f"Farmer query: {user_query}")

        tasks = self.plan_tasks(user_query)
        soil = self.tools.read_soil_sensor("DEMO_SOIL_NODE_01", self.moisture_pct)
        weather = self.tools.get_weather_forecast(
            profile.location, self.rain_probability_pct, self.max_temperature_c
        )

        moisture_is_low = soil["moisture_pct"] < profile.moisture_threshold_pct
        rain_is_likely = (
            weather["rain_probability_pct"] >= profile.rain_hold_threshold_pct
        )
        irrigation_needed = moisture_is_low and not rain_is_likely

        if irrigation_needed:
            irrigation_action = (
                "Consider light irrigation (approximately 45-50 mm) within 24 hours, "
                "subject to field inspection and local agronomist guidance."
            )
        elif rain_is_likely:
            irrigation_action = (
                "Hold irrigation for now and reassess after the forecast rainfall."
            )
        else:
            irrigation_action = (
                "No irrigation trigger from the current demonstration thresholds; "
                "continue monitoring soil moisture."
            )

        crop_stage = self._crop_stage(profile.crop, profile.days_after_sowing)
        advisory = {
            "crop_stage": crop_stage,
            "irrigation_needed_by_rules": irrigation_needed,
            "diagnostic_note": (
                "Leaf yellowing cannot be diagnosed from moisture and weather values "
                "alone. Inspect the crop for nutrient deficiency, pests, disease, "
                "waterlogging and other field conditions."
            ),
            "action_plan": [
                irrigation_action,
                "Check the soil-test result and local crop recommendation before any "
                "fertilizer application. The 45 kg/acre urea figure in the original "
                "classroom scenario is illustrative, not a universal dose.",
                "Record whether the farmer followed the advice and review crop response.",
            ],
            "safety_note": (
                "Course prototype only. Sensor values, weather values and thresholds "
                "are simulated. Confirm field conditions and obtain local agronomic "
                "advice before taking action. No physical action or SMS is dispatched."
            ),
        }

        self.memory.remember(
            f"Advisory generated; irrigation rule = {irrigation_needed}"
        )

        return {
            "project": "AgriSense Field Advisor",
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "execution_mode": "DEMONSTRATION_WITH_SIMULATED_TOOLS",
            "farmer_query": user_query,
            "plan_executed": tasks,
            "farm_profile": {
                **asdict(profile),
                "crop_stage": crop_stage,
            },
            "sensor_data": soil,
            "weather": weather,
            "validation": {
                "moisture_threshold_pct": profile.moisture_threshold_pct,
                "rain_hold_threshold_pct": profile.rain_hold_threshold_pct,
                "moisture_is_low": moisture_is_low,
                "rain_is_likely": rain_is_likely,
                "irrigation_needed": irrigation_needed,
                "explanation": (
                    f"Soil moisture ({soil['moisture_pct']:.1f}%) is "
                    f"{'below' if moisture_is_low else 'at/above'} the "
                    f"{profile.moisture_threshold_pct:.1f}% demonstration threshold; "
                    f"rain probability is {weather['rain_probability_pct']:.1f}%."
                ),
            },
            "advisory": advisory,
            "session_memory": [asdict(event) for event in self.memory.short_term_context],
        }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the AgriSense Field Advisor demonstration prototype."
    )
    parser.add_argument("--query", default=(
        "My wheat crop is about three weeks old and the leaves look slightly pale. "
        "What should I do?"
    ))
    parser.add_argument("--location", default="Meerut, Uttar Pradesh")
    parser.add_argument("--crop", default="Wheat (HD-2967)")
    parser.add_argument("--days-after-sowing", type=int, default=21)
    parser.add_argument("--moisture", type=float, default=21.5,
                        help="Simulated soil-moisture percentage (0-100).")
    parser.add_argument("--rain-probability", type=float, default=0.0,
                        help="Simulated rain probability percentage (0-100).")
    parser.add_argument("--max-temperature", type=float, default=28.0)
    parser.add_argument("--output", type=Path, help="Optional path for a JSON output file.")
    args = parser.parse_args()

    if not 0 <= args.moisture <= 100:
        parser.error("--moisture must be between 0 and 100")
    if not 0 <= args.rain_probability <= 100:
        parser.error("--rain-probability must be between 0 and 100")
    if args.days_after_sowing < 0:
        parser.error("--days-after-sowing cannot be negative")
    if args.max_temperature < -30 or args.max_temperature > 65:
        parser.error("--max-temperature must be between -30 and 65 Celsius")
    return args


def main() -> None:
    args = parse_args()
    profile = FarmProfile(
        location=args.location,
        crop=args.crop,
        days_after_sowing=args.days_after_sowing,
    )
    agent = AgriSenseAgent(
        profile=profile,
        moisture_pct=args.moisture,
        rain_probability_pct=args.rain_probability,
        max_temperature_c=args.max_temperature,
    )
    result = agent.reason_and_act(args.query)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    print(rendered)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"\nJSON result saved to: {args.output}")


if __name__ == "__main__":
    main()
