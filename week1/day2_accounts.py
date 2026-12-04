
class BankAccount:
    interest_rate = 0.04
    total_accounts = 0
    def __init__(self, owner, balance =None):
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

    @classmethod
    def from_string(cls, string):
        owner,balance = string.split("-")
        return cls( owner, int(balance))

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

class SavingsAccount(BankAccount):
     
    def __init__(self, owner, balance):
         super().__init__(owner, balance)
         
    def withdraw(self, amount):
            if self.balance - amount < 1000:
                raise ValueError('Low balance, Need atleast 1000')
            else:
                self.balance = self.balance - amount
                return self.balance 

class CurrentAccount(BankAccount):
     
    def __init__(self, owner, balance):
         super().__init__(owner, balance)
         
    def withdraw(self, amount):
            if self.balance - amount < -5000:
                raise ValueError('Low balance, Need atleast -5000')
            else:
                self.balance = self.balance - amount
                return self.balance 
    def getbalance(self):
            return self.balance 


acc1 = BankAccount("A", 100)
acc2 = BankAccount("B", 200)

acc3 = BankAccount.from_string("Rahul-5000")

acc4 = CurrentAccount("Abhi", 5000)

acc4.deposit(100000)
print(acc4.withdraw(1000000))
print(acc4.getbalance())



# BankAccount.interest_rate = 0.05
# print(acc1.interest_rate, acc2.interest_rate)

# acc1.interest_rate = 0.10
# print(acc1.interest_rate, acc2.interest_rate)
# print(BankAccount.interest_rate)




    
