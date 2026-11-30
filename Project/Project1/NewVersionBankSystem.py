balance = 2490

atm_bills = {
    100: 50,
    50: 20,
    20: 300,
    10: 0,
    5: 200,
    1: 10
}
def atm_simulation(balance, amount, atm_bills):

    # Validation
    if amount <= 0:
        print("Error: Amount must be greater than 0.")
        return balance

    if amount > balance:
        print("Transaction Failed: Insufficient balance.")
        return balance

    # Calculate required bills
    withdrawal_breakdown = {}
    remaining_amount = amount

    for cash in [100, 50, 20, 10, 5, 1]:

        if remaining_amount <= 0:
            break

        needed = remaining_amount // cash
        available = atm_bills[cash]

        use_count = min(needed, available)

        if use_count > 0:
            withdrawal_breakdown[cash] = use_count
            remaining_amount -= use_count * cash

    # Check ATM cash availability
    if remaining_amount > 0:
        print("Transaction Failed: Not enough ATM cash.")
        return balance

    # Update ATM inventory
    for denom, count in withdrawal_breakdown.items():
        atm_bills[denom] -= count

    # Update bank balance
    balance -= amount

    # Display transaction result
    print("\nTransaction Successful!")
    print(f"You received: ${amount}")

    for denom, count in withdrawal_breakdown.items():
        print(f"{count} of ${denom} bill")

    print(f"Your remaining balance: ${balance}")

    print("\nRemaining ATM bills:")

    for denom, count in atm_bills.items():
        print(f"${denom}: {count}")
    return balance

while balance > 0:

    try:
        amount = int(input("\nPlease input your withdraw amount: "))

    except ValueError:
        print("Invalid input. Please enter an integer.")
        continue

    balance = atm_simulation(balance, amount, atm_bills)
print("Your bank balance is empty.")