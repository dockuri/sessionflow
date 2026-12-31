"""Offline SzybkaWycena synthetic pilot helpers. Preview only, no customer data."""
import json
from pathlib import Path
from sessionflow import Preference, Variant, aggregate, recommend

DEFAULT_PILOT_PATH = Path(__file__).resolve().parent.parent / "examples" / "szybkawycena_pilot.json"


def load_pilot(path=DEFAULT_PILOT_PATH):
    """Load the synthetic pilot definition JSON without network or external dependencies."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("synthetic") is not True or data.get("contains_customer_data") is not False:
        raise ValueError("pilot fixture must be explicitly synthetic without customer data")
    return data


def pilot_variants(data):
    """Build immutable Variant instances from a loaded pilot fixture."""
    return tuple(
        Variant(
            id=item["id"],
            revision=item["revision"],
            vertical=item["vertical"],
            contract=item["contract"],
            qualified=item.get("qualified", True),
            supported=item.get("supported", True),
            simplification=item.get("simplification", False),
        )
        for item in data["variants"]
    )


def preview_pilot(data, preference=Preference()):
    """Return a non-authoritative preview recommendation for the pilot vertical."""
    return recommend(pilot_variants(data), data["vertical"], preference)


def summarize_pilot(data, minimum=5):
    """Aggregate synthetic pre-counted cohorts with small-group suppression."""
    cohorts = [
        (row["variant"], row["total"], row["completed"], row["errors"])
        for row in data["synthetic_cohorts"]
    ]
    return aggregate(cohorts, minimum=minimum)
