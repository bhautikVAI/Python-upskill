"""Simple unit converter from topic 6, now with type hints.

float also accepts int, so km_to_miles(10) is fine.
"""


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles / 0.621371


def c_to_f(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kg_to_lb(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.20462


def lb_to_kg(lb: float) -> float:
    """Convert pounds to kilograms."""
    return lb / 2.20462
