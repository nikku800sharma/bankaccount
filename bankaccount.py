class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited. New Balance: ₹{self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn. Remaining Balance: ₹{self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"Account {self.acc_no} ({self.name}) Balance: ₹{self.balance}")


# ---- Menu Driven Program ----
accounts = {}

def create_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return
    name = input("Enter Account Holder Name: ")
    initial_deposit = float(input("Enter Initial Deposit: "))
    accounts[acc_no] = BankAccount(acc_no, name, initial_deposit)
    print("✅ Account created successfully!")

def access_account():
    acc_no = input("Enter Account Number: ")
    if acc_no not in accounts:
        print("❌ Account not found!")
        return
    acc = accounts[acc_no]
    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Check Balance\n4. Exit Account")
        choice = input("Choose option: ")
        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            acc.deposit(amount)
        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            acc.withdraw(amount)
        elif choice == "3":
            acc.check_balance()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

# ---- Main Loop ----
while True:
    print("\n--- Bank Account App ---")
    print("1. Create Account\n2. Access Account\n3. Exit")
    option = input("Choose option: ")
    if option == "1":
        create_account()
    elif option == "2":
        access_account()
    elif option == "3":
        print("Thank you for using Bank App!")
        break
    else:
        print("Invalid choice.")
