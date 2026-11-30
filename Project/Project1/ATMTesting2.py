

atm_bill = {
    100: 50,
    50: 20,
    20: 300,
    10: 0,
    5: 200,
    1: 10
}

def show_atm_cash():
    print("\nCash inside the ATM:")
    total = 0
    for bill in atm_bill:
        print(f"${bill} bill cash: {atm_bill[bill]}")
       

def atm_simulation():
    user_balance = 2490
    while True:
        withdraw_amount = int(input("\nEnter your withdraw amount(enter -1 to exit the program):"))

        if withdraw_amount == -1:
            print("\n\tThank You for using ATM!\n")
            break

        if withdraw_amount <= 0 or withdraw_amount > user_balance:
            print("Invalid amount or not enough money")
            return

        remaining = withdraw_amount
        received = {}

        for bill in [100, 50, 20, 10, 5, 1]:
            count = remaining // bill

            if count > atm_bill[bill]:
                count = atm_bill[bill]

            received[bill] = count
            remaining = remaining - count * bill

        if remaining != 0:
            print("The ATM can not give that exact amount!")
            return

        user_balance = user_balance - withdraw_amount

        for bill in received:
            atm_bill[bill] = atm_bill[bill] - received[bill]

        print("Your received:")
        for bill in received:
            if received[bill] > 0:
                print(f"{received[bill]} of ${bill}")

        print(f"In your bank account, you will still have ${user_balance}")

        show_atm_cash()

atm_simulation()