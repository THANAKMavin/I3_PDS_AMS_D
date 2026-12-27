total_amount = {"balance": 2490,
                "100$": 50,
                "50$": 20,
                "20$": 300,
                "10$": 0,
                "5$":200,
                "1$": 10}

def withdraw(amount):
    global total_amount
    if amount > 0 and amount <= total_amount["balance"]:
        print(f"Transaction successful. You have withdrawn ${amount}.")
        total_amount["balance"] -= amount
        print(f"Your remaining balance: ${total_amount['balance']}")
    else:
        print("Invalid withdrawal amount.")

def floor_divide(amount):
    if amount > 0 and amount <= total_amount["balance"]:
        denominations = [100, 50, 20, 5, 1]
        result = {}
        for denom in denominations:
            count = amount // denom
            if count > 0 :
                result[f"{denom}$"] = count
                amount -= count * denom
        return result
    else:
        denominations = [100, 50, 20, 5, 1]
        result = {}
        for denom in denominations:
            result[f"{denom}$"] = 0
        return result


while True:
    input_amount = int(input("Enter the amount to withdraw: "))
    if input_amount > 0 and input_amount <= total_amount["balance"]:
        break
    print("Invalid withdrawal amount. Please try again.")

result = floor_divide(input_amount)
withdraw(input_amount)

if result:
    print(f"You have received: {input_amount}$")
    for denom, count in result.items():
        print(f"{count} of {denom} bills")
else:
    print("Invalid withdrawal amount.")

print("Remaining in the machine:")
print(f" 100$ - {total_amount["100$"]-result.get('100$', 0)}")
print(f" 50$ - {total_amount["50$"]-result.get('50$', 0)}")
print(f" 20$ - {total_amount["20$"]-result.get('20$', 0)}")
print(f" 10$ - {total_amount["10$"]-result.get('10$', 0)}")
print(f" 5$ - {total_amount["5$"]-result.get('5$', 0)}")
print(f" 1$ - {total_amount["1$"]-result.get('1$', 0)}")