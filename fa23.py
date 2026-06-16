
accounts = {}
next_account_number = 1

# Account Creation
def create_account(name, initial_balance):
    global next_account_number
    accounts[next_account_number] = {"name": name, "balance": initial_balance}
    print(f"Account created! Account number: {next_account_number}")
    next_account_number += 1
    return next_account_number - 1

# Deposit money
def deposit(account_number, amount):
    if account_number in accounts:
        accounts[account_number]["balance"] += amount
        print(f"Deposited ${amount:.2f}. New balance: ${accounts[account_number]['balance']:.2f}")
        return accounts[account_number]["balance"]
    else:
        print("Invalid account number!")

# Withdraw money
def withdraw(account_number, amount):
    if account_number in accounts:
        if accounts[account_number]["balance"] >= amount:
            accounts[account_number]["balance"] -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${accounts[account_number]['balance']:.2f}")
            return accounts[account_number]["balance"]
        else:
            print("Insufficient funds!")
    else:
        print("Invalid account number!")

# Check balance
def check_balance(account_number):
    if account_number in accounts:
        print(f"Account balance: ${accounts[account_number]['balance']:.2f}")
        return accounts[account_number]["balance"]
    else:
        print("Invalid account number!")

def main():
    while True:
        print("\n--- Banking System ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter your name: ")
            initial_balance = float(input("Enter initial balance: "))
            create_account(name, initial_balance)

        elif choice == "2":
            acc_num = int(input("Enter account number: "))
            amount = float(input("Enter amount to deposit: "))
            deposit(acc_num, amount)

        elif choice == "3":
            acc_num = int(input("Enter account number: "))
            amount = float(input("Enter amount to withdraw: "))
            withdraw(acc_num, amount)

        elif choice == "4":
            acc_num = int(input("Enter account number: "))
            check_balance(acc_num)

        elif choice == "5":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


main()
