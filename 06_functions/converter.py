"""Simple unit converter. Every function does one conversion."""


def km_to_miles(km):
    """Convert kilometers to miles."""
    return km * 0.621371


def miles_to_km(miles):
    """Convert miles to kilometers."""
    return miles / 0.621371


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kg_to_lb(kg):
    """Convert kilograms to pounds."""
    return kg * 2.20462


def lb_to_kg(lb):
    """Convert pounds to kilograms."""
    return lb / 2.20462
