# 
class BankAccount: 
    '''
    It creates a bank account and allows for withdrawals and deposits
    '''
    def __init__(self, id, name, balance = 0): 
        self.id = id
        self.name = name
        self.balance = balance

    def __str__(self):
        return f"The account {self.id} of {self.name} has a balance of R${self.balance:.2f}"

    def deposit(self, value):
        self.balance += value
        print(f"authorized deposit of {value:.2f} in account {self.id}")

    def withdraw(self, value): 
        if value > self.balance: 
            print(f"Witdraw denied of R${value:.2f} on account {self.id}: Insufficient balance.")
        else:
            self.balance -= value
            print(f"authorized withdraw of R${value:.2f} in account {self.id}")

print()

account1 = BankAccount(112, "Luke Skywalker", 3000)
account1.deposit(500)
account1.withdraw(2_000_000)
print(account1)

print()