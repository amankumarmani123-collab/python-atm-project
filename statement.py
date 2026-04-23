from operations import transaction


def show_statement():

    print("\n===== TRANSACTION HISTORY =====")

    if len(transaction) == 0:
        print("No transactions yet")

    else:
        for record in transaction:
            print(record)