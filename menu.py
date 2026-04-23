from operations import withdraw_money, deposit_money, check_balance
from statement import show_statement


def start_menu():

    while True:

        print("\n===== ATM SYSTEM =====")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            withdraw_money()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            show_statement()

        elif choice == "5":
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")



