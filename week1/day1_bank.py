
class BankAccount:
    interest_rate = 0.04
    total_accounts = 0
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance if balance else 0
        BankAccount.total_accounts+=1

    def deposit(self, amount):
        self.balance+= amount
        return self.balance


    def withdraw(self, amount):
        if self.balance < amount:
            raise ValueError('Low balance')
        else:
            self.balance = self.balance - amount
            return self.balance 


acc1 = BankAccount("A", 100)
acc2 = BankAccount("B", 200)

BankAccount.interest_rate = 0.05
print(acc1.interest_rate, acc2.interest_rate)

acc1.interest_rate = 0.10
print(acc1.interest_rate, acc2.interest_rate)
print(BankAccount.interest_rate)


    
