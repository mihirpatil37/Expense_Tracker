import csv

def tracker():

    amount = input("\nEnter expense amount: ")
    category=input("Enter category: ")
    print(f"\n Added: {amount}€ - {category}.\n")
    return amount, category


def save_expense(amount, category):

    with open ("expense_tracker.csv", 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([amount, category])

def view_expenses():
    print("\nYour expenses are as follows: \n")
    with open ("expense_tracker.csv", newline='') as file:
        expense = csv.reader(file)
        for row in expense:
            amount = row[0]
            category = row[1]
            print(f"Value: {amount}€ | Category: {category}.")


def total():
    with open("expense_tracker.csv", newline="") as file:
        expense = csv.reader(file)
        total = 0
        for row in expense:
            amount_r = float(row[0])
            total+=amount_r
        print(f"Total: {total}€")



while True:
    print("\nWhat you want to do?")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Quit \n")
    choice = input("Enter your choice:")

    if choice == "1":
        a,b = tracker()
        c = save_expense(a,b)
    elif choice == "2":
        print("\n------------ Your Expenses -----------")
        view_expenses()
        print("----------------------------------------")
        total()
    elif choice == "3":
        print("Bye, see you again")
        break
    else:
        print("\n'You entered wrong input, please try again.'")

