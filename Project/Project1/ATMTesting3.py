class Account:
    def __init__(self, balance):
        self.balance = balance

    def get_balance(self):
        return self.balance

    def deduct(self, amount):
        self.balance -= amount


class CashDrawer:
    DENOMINATIONS = [100, 50, 20, 10, 5, 1]  # largest first

    def __init__(self, stock):
        self.stock = dict(stock)  # {denomination: count}

    def total_cash(self):
        return sum(d * c for d, c in self.stock.items())

    def plan(self, amount):
        """Work out which bills to give. Returns dict, or None if impossible.
        Does NOT change the stock."""
        result = {}
        remaining = amount
        for denom in self.DENOMINATIONS:
            used = min(remaining // denom, self.stock.get(denom, 0))
            if used > 0:
                result[denom] = used
                remaining -= used * denom
        return result if remaining == 0 else None

    def dispense(self, bills):
        """Remove the planned bills from the stock."""
        for denom, count in bills.items():
            self.stock[denom] -= count

    def display(self):
        for denom in self.DENOMINATIONS:
            print(f"  ${denom} bill cash: {self.stock.get(denom, 0)}")


class ATM:
    def __init__(self, account, drawer):
        self.account = account
        self.drawer = drawer

    def show_status(self):
        print(f"In your bank account, you have a total of ${self.account.get_balance()}")
        self.drawer.display()

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
            return
        if amount > self.account.get_balance():
            print("Insufficient funds in your account.")
            return
        if amount > self.drawer.total_cash():
            print("The ATM doesn't have enough cash.")
            return

        bills = self.drawer.plan(amount)
        if bills is None:
            print("The ATM can't make that exact amount with its bills.")
            return

        # everything is valid, so now change the data
        self.drawer.dispense(bills)
        self.account.deduct(amount)

        received = " and ".join(f"{c} of ${d}" for d, c in bills.items())
        print(f"\nYou receive {received}.")
        print(f"In your bank account, you will still have ${self.account.get_balance()}")
        for d in bills:
            print(f"  ${d} bill cash remain: {self.drawer.stock[d]}")


def main():
    account = Account(2490)
    drawer = CashDrawer({100: 50, 50: 20, 20: 300, 10: 0, 5: 200, 1: 10})
    atm = ATM(account, drawer)

    atm.show_status()
    while True:
        text = input("\nEnter amount to withdraw (or 'q' to quit): ").strip()
        if text.lower() == "q":
            break
        if not text.isdigit():
            print("Please enter a whole number.")
            continue
        atm.withdraw(int(text))


if __name__ == "__main__":
    main()