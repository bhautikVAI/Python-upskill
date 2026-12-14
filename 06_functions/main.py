# Topic 6 - Functions
# uses the functions from converter.py

import converter


def show(value, from_unit, to_unit, result, decimals=2):
    """Print one conversion in a nice way. decimals has a default value of 2."""
    print(f"{value} {from_unit} = {round(result, decimals)} {to_unit}")


# positional arguments (order matters)
show(10, "km", "miles", converter.km_to_miles(10))
show(26.2, "miles", "km", converter.miles_to_km(26.2))

# keyword argument to change the default
show(37, "C", "F", converter.c_to_f(37), decimals=1)
show(98.6, "F", "C", converter.f_to_c(98.6), decimals=1)

# all keyword arguments, order doesn't matter now
show(result=converter.kg_to_lb(70), value=70, from_unit="kg", to_unit="lb")
show(150, "lb", "kg", converter.lb_to_kg(150))

print()

# docstrings can be read from code
print("km_to_miles:", converter.km_to_miles.__doc__)
print("c_to_f:", converter.c_to_f.__doc__)

# small interactive part
print()
km = input("Enter distance in km (or press Enter to skip): ").strip()
if km != "":
    km = float(km)
    show(km, "km", "miles", converter.km_to_miles(km))
