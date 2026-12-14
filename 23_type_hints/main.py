# Topic 23 - the unit converter from topic 6, now with type hints on every function

import converter


def show(value: float, from_unit: str, to_unit: str, result: float, decimals: int = 2) -> None:
    """Print one conversion in a nice way. Returns nothing, so -> None."""
    print(f"{value} {from_unit} = {round(result, decimals)} {to_unit}")


def parse_number(text: str) -> float | None:
    """Turn text into a float, or None if it is not a number."""
    try:
        return float(text)
    except ValueError:
        return None


def convert_all(distances_km: list[float]) -> dict[str, float]:
    """Convert many km values to miles at once."""
    result: dict[str, float] = {}
    for km in distances_km:
        result[f"{km} km"] = round(converter.km_to_miles(km), 2)
    return result


show(10, "km", "miles", converter.km_to_miles(10))
show(37, "C", "F", converter.c_to_f(37), decimals=1)
show(70, "kg", "lb", converter.kg_to_lb(70))

print(convert_all([5, 10, 21.1, 42.2]))

text = input("Enter km (or press Enter to skip): ").strip()
if text:
    km = parse_number(text)
    if km is None:
        print(f"'{text}' is not a number")
    else:
        # here VS Code knows km is a float, not None
        show(km, "km", "miles", converter.km_to_miles(km))
