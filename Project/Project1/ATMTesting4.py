def atm_simulation():
    balance = 2490
    atm_bills = {100: 50, 50: 20, 20: 300, 10: 0, 5: 200, 1: 10}

    while True:
        text = input("\nEnter amount to withdraw (or q to quit): ")

        # Quit option
        if text == "q":
            print("Thank you!")
            break

        # Make sure it is a number
        if not text.isdigit():
            print("Please enter a whole number")
            continue

        amount = int(text)

        # Check the amount
        if amount <= 0 or amount > balance:
            print("Invalid amount or not enough money")
            continue

        # Find the bills to give
        remaining = amount
        given = {}

        for bill in [100, 50, 20, 10, 5, 1]:
            count = remaining // bill
            if count > atm_bills[bill]:
                count = atm_bills[bill]
            if count > 0:
                given[bill] = count
                remaining = remaining - count * bill

        # If something is left over, the ATM can't make the amount
        if remaining != 0:
            print("The ATM cannot give that exact amount")
            continue

        # Update the balance and the bills
        balance = balance - amount
        for bill in given:
            atm_bills[bill] = atm_bills[bill] - given[bill]

        # Show the result
        print("You receive:")
        for bill in given:
            print(f"{given[bill]} of ${bill}")

        print(f"In your bank account, you will still have ${balance}")
        for bill in given:
            print(f"${bill} bill cash remain: {atm_bills[bill]}")


atm_simulation()