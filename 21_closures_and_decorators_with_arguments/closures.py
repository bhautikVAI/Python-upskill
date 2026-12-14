# Topic 21 - Closures
# A closure is an inner function that remembers variables from the outer function,
# even after the outer function has finished running.


def make_greeting(greeting):
    def greet(name):
        return f"{greeting}, {name}!"    # greeting comes from the outer function
    return greet


say_hi = make_greeting("Hi")
say_namaste = make_greeting("Namaste")

print(say_hi("Riya"))
print(say_namaste("Amit"))

# make_greeting has finished, but "Namaste" is still saved inside the closure:
print("saved in the closure:", say_namaste.__closure__[0].cell_contents)

print("-" * 40)


# ---- practical one: price with tax ----
def make_price_calculator(tax_percent):
    def final_price(price):
        return round(price + price * tax_percent / 100, 2)
    return final_price


with_gst_18 = make_price_calculator(18)
with_gst_5 = make_price_calculator(5)
print("1000 with 18% GST:", with_gst_18(1000))
print("1000 with 5% GST: ", with_gst_5(1000))

print("-" * 40)


# ---- closure + nonlocal: every counter keeps its own count ----
def make_counter():
    count = 0

    def increase():
        nonlocal count      # without this -> UnboundLocalError (topic 7)
        count += 1
        return count

    return increase


counter_a = make_counter()
counter_b = make_counter()
counter_a()
counter_a()
print("counter a:", counter_a())    # 3
print("counter b:", counter_b())    # 1, b has its own count
