"""Offline RiseForge scenario validation. No network or API calls."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("scenario.json")
scenario = json.loads(path.read_text(encoding="utf-8"))
assert scenario["execution"] == "manual_only"
assert 10 <= scenario["rounds"] <= 100
assert len(scenario["agents"]) >= 3
a = scenario["assumptions"]
assert a["price_brl"] > 0 and a["product_cost_brl"] >= 0
assert 0 <= a["gym_commission_rate"] <= 1
assert a["subscribers"] >= 0
for agent in scenario["agents"]:
    assert agent["role"] and agent["goal"]
commission = a["price_brl"] * a["gym_commission_rate"]
gross = a["price_brl"] - a["product_cost_brl"] - commission
print(f"Scenario valid: {scenario['name']}")
print(f"Contribution before missing costs: R$ {gross:.2f}")
missing = [k for k, v in scenario["costs"].items() if v is None]
print("Missing costs: " + ", ".join(missing))
print("Offline validation only. No simulation or network request was made.")
