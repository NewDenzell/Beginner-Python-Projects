import json

name = (input("What is your name? "))
input(f"Welcome back to CashClap, {name}! Please press ENTER to proceed!")


acc = {
    "owner": name,
    "balance": 500,
    "history": []
    }

def save_data(acc):
    with open("cashclap_data.json", "w") as file:
        json.dump(acc, file)

try:
    with open("cashclap_data.json", "r") as file:
        acc = json.load(file)
except FileNotFoundError:
    acc = {
        "owner": name,
        "balance": 500,
        "history": []
    }

def deposit(acc, amount):
    acc["balance"] = acc["balance"] + amount
    acc["history"].append(f"+{amount} PHP")

def withdraw(acc, amount):
    if amount > acc["balance"]:
        print("Insufficient Balance! Please try a smaller amount. ")
    else:
        acc["balance"] = acc["balance"] - amount
        acc["history"].append(f"-{amount} PHP")
        (input("Withdrawal successful! Press ENTER to proceed to the menu!"))

while True:
    print()
    print(f"Current Balance: {acc['balance']} PHP")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. View History")
    print("4. Exit")
    
    try:
        option = (int(input("Please select the number with the option you wish to proceed with. ")))
        if option == 1:
            try:
                print()
                amount = (int(input("How much would you like to deposit? ")))
                if amount > 0:
                    deposit(acc, amount)
                    save_data(acc)
                    (input("Deposit successful! Press ENTER to proceed to the menu!"))
                else:
                    (input("Whoops! Please type in a POSITIVE number next time! Press ENTER to proceed to the menu!"))
            except ValueError:
                (input("Whoops! Please type a valid number! Press ENTER to proceed to the menu!"))
        elif option == 2:
            try:
                print()
                amount = (int(input("How much would you like to withdraw? ")))
                if amount > 0:
                    withdraw(acc, amount)
                    save_data(acc)
                else:
                    (input("Whoops! Please type in a POSITIVE number next time! Press ENTER to proceed to the menu!"))
            except ValueError:
                (input("Whoops! Please type a valid number! Press ENTER to proceed to the menu!"))
        elif option == 3:
            print()
            print("Transcation History:")
            for item in acc["history"]:
                print(item)
            (input("Press ENTER to proceed to the menu!"))
        elif option == 4:
            print("Thank you for using this app! We hope to see you again soon")
            break
        else:
            (int(input("Invalid option! Please select the number with the option you wish to proceed with. ")))
    except ValueError:
        (int(input("Whoops, that's NOT a number! Please select the number with the option you wish to proceed with. ")))
    


