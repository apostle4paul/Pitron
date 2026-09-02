class Account:

    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def deposit(self, amount):
        if amount < 0:
            print("Deposit cannot be negative.")
            return

        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount < 0:
            print("Withdrawal cannot be negative.")
            return

        if amount > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= amount
        print(f"Withdrawn: {amount}")

class SavingAccount(Account):
    def __init__(self,rate=0.15):
        super().__init__(self.owner, self.account_number, self.balance)
        self.rate=rate
    def add_interest(self):
        balance+= balance*rate + balance
    






# accounts created 
account1 = Account("jemal", "MMM001", 1000)
account2 = Account("Abebe", "MMM002", 500)



account1.deposit(500)
account1.withdraw(200)

account2.deposit(300)
account2.withdraw(100)


print("\nAccount 1")
print("Owner:", account1.owner)
print("Account Number:", account1.account_number)
print("Balance:", account1.balance)

print("\nAccount 2")
print("Owner:", account2.owner)
print("Account Number:", account2.account_number)
print("Balance:", account2.balance)

# example for the invalid transactions

account1.deposit(-100)
account2.withdraw(1000)