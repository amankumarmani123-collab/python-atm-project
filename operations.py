balance = 10000
transaction = []


def check_balance():
    print("Current balance:", balance)


def withdraw_money():

    global balance

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount")

    elif amount > balance:
        print("Insufficient balance")

    else:
        balance = balance - amount

        transaction.append("Withdraw Rs " + str(amount))

        print("Withdrawal successful")
        print("Remaining balance:", balance)


def deposit_money():

    global balance

    amount = int(input("Enter deposit amount: "))

    if amount <= 0:
        print("Invalid amount")

    else:
        balance = balance + amount

        transaction.append("Deposit Rs " + str(amount))

        print("Deposit successful")
        print("Updated balance:", balance)