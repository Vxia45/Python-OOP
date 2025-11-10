class Bank_account:
    def __init__(self, balance, interest):
        self.__balance = balance
        self.__interest = interest
        self.__transactions = []

    def deposit(self, amount):
        self.__balance += amount
        self.__transactions.append(f"Deposited: {amount}")

    def withdraw(self, amount):
        self.__balance -= amount
        self.__transactions.append(f"Withdrew: {amount}")

    def add_interest(self):
        interest_amount = self.__balance * self.__interest
        self.__balance += interest_amount
        self.__transactions.append(f"Interest added: {interest_amount}")

    def transactions(self):
        return self.__transactions
    
    def show(self):
        return f"Balance: {self.__balance}, Interest: {self.__interest}%, Transactions: {len(self.__transactions)}"
    
account1 = Bank_account(1200, 0.3)
account1.deposit(100)
account1.withdraw(50)
account1.add_interest()
print(account1.transactions())
print(account1.show())
