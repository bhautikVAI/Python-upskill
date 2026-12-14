# Topic 3 - FizzBuzz
# multiple of 3 -> Fizz, multiple of 5 -> Buzz, both -> FizzBuzz

for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:   # this check has to be first
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
