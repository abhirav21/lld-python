

class BankAccount:
    interest_rate = 0.04
    total_accounts = 0
    def __init__(self, owner, balance =None):
        self.owner = owner
        self._balance = balance if balance else 0
        BankAccount.total_accounts+=1


    def deposit(self, amount):
        self._balance+= amount
        return self._balance


    def withdraw(self, amount):
        if self._balance < amount:
            raise ValueError('Low balance')
        else:
            self._balance = self._balance - amount
            return self._balance 

    @classmethod
    def from_string(cls, string):
        owner,balance = string.split("-")
        return cls( owner, int(balance))

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

    @property
    def balance(self):
        return self._balance

    def __repr__(self):
        return (f"{type(self).__name__}(owner={self.owner!r}, balance={self._balance!r})")

class SavingsAccount(BankAccount):
     
    def __init__(self, owner, balance):
        super().__init__(owner, balance)
    

         
         
    def withdraw(self, amount):
            if self._balance - amount < 1000:
                raise ValueError('Low balance, Need atleast 1000')
            else:
                self._balance = self._balance - amount
                return self._balance 

class CurrentAccount(BankAccount):
     
    def __init__(self, owner, balance):
         super().__init__(owner, balance)
         
    def withdraw(self, amount):
            if self._balance - amount < -5000:
                raise ValueError('Low balance, Need atleast -5000')
            else:
                self._balance = self._balance - amount
                return self._balance 
    def getbalance(self):
            return self._balance 


# acc1 = BankAccount("A", 100)
# acc2 = BankAccount("B", 200)

# acc3 = BankAccount.from_string("Rahul-5000")

# acc4 = CurrentAccount("Abhi", 5000)

# acc4.deposit(100000)
# print(acc4.withdraw(1000000))
# print(acc4.getbalance())



# BankAccount.interest_rate = 0.05
# print(acc1.interest_rate, acc2.interest_rate)

# acc1.interest_rate = 0.10
# print(acc1.interest_rate, acc2.interest_rate)
# print(BankAccount.interest_rate)




    



acc = SavingsAccount("Abhirav", 5000)
print(acc.balance)   # 5000          ← read like an attribute, no ()
acc.deposit(100)
print(acc.balance)   # 5100

print(acc)           # SavingsAccount(owner='Abhirav', balance=5100)
acc._balance = 999
try:
   acc.balance = 999   
except AttributeError as e: print("Error:", e)

