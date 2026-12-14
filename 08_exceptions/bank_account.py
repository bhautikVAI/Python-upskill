# Topic 8 - Exceptions
# BankAccount where withdraw() raises my own error


class InsufficientFundsError(Exception):
    """Raised when someone tries to take out more money than they have."""

    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"tried to withdraw {amount:.2f} but balance is only {balance:.2f}")


class InvalidAmountError(Exception):
    """Raised when the amount typed by the user is not a number."""


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be more than 0")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be more than 0")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount


def parse_amount(text):
    # float("abc") gives a ValueError. I change it to my own error,
    # "from e" keeps the original error attached (e.__cause__)
    try:
        return float(text)
    except ValueError as e:
        raise InvalidAmountError(f"'{text}' is not a valid amount") from e


account = BankAccount("Riya", 1000)
account.deposit(250)
print(f"{account.owner} has {account.balance:.2f}")

# pretend these were typed by the user
inputs = ["500", "abc", "900", "-50", "100"]

for text in inputs:
    print()
    print("Withdraw:", text)
    try:
        amount = parse_amount(text)
        account.withdraw(amount)
    except InvalidAmountError as e:
        print("  Invalid input:", e)
        print("  Original error:", repr(e.__cause__))
    except InsufficientFundsError as e:
        print("  Not enough money:", e)
    except ValueError as e:
        print("  Wrong amount:", e)
    else:
        # only runs when there was NO error
        print(f"  Success, new balance: {account.balance:.2f}")
    finally:
        # always runs, error or not
        print("  (transaction closed)")


# Why a bare "except:" is a bug
print()
print("Bare except example:")


def bad_withdraw():
    try:
        acount.withdraw(10)     # typo! should be "account"
    except:
        print("  Something went wrong with the withdraw")


bad_withdraw()
# The real problem is a NameError (typo), but the bare except hides it and
# prints a wrong message. It even catches Ctrl+C (KeyboardInterrupt).
# Always catch the specific error you expect.
