class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"

    def __str__(self):
        return (f"{self.amount} {self.currency}")

    def __add__(self, other):
        if other.currency != self.currency:
            raise ValueError("Different currencies")
        return Money(self.amount + other.amount, self.currency)

    def __lt__(self, other):
        if other.currency != self.currency:
                raise ValueError("Different currencies")
        return self.amount < other.amount

    def __eq__(self, other):
        if other.currency != self.currency:
            return False
        return self.amount == other.amount



a = Money(100, "INR")
b = Money(50, "INR")
c = Money(10, "USD")

# print(a)              # 100 INR                  ← __str__
# print(repr(a))        # Money(100, 'INR')        ← __repr__
# print([a, b])         # [Money(100, 'INR'), Money(50, 'INR')]   ← lists use __repr__!

# print(a + b)          # 150 INR                  ← __add__ returns a NEW Money
print(a == Money(100, "INR"))   # True           ← __eq__
# print(b < a)          # True                     ← __lt__
# print(sorted([a, b])) # [Money(50, 'INR'), Money(100, 'INR')]   ← works because of __lt__

# a + c                 # ValueError: Cannot add INR and USD
    

    
#Corrected


class Money:
    def __init__(self, amount, currency):
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount} {self.currency}"

    def _check_same_currency(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Cannot combine {self.currency} and {other.currency}")

    def __add__(self, other):
        self._check_same_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __lt__(self, other):
        self._check_same_currency(other)
        return self.amount < other.amount

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency


a = Money(100, "INR")
b = Money(50, "INR")
c = Money(10, "USD")

print(a)                         # 100 INR
print(repr(a))                   # Money(100, 'INR')
print([a, b])                    # [Money(100, 'INR'), Money(50, 'INR')]
print(a + b)                     # 150 INR
print(a == Money(100, "INR"))    # True
print(b < a)                     # True
print(sorted([a, b]))            # [Money(50, 'INR'), Money(100, 'INR')]
print(c in [a, b])               # False
print(a == 100)                  # False

try:
    a + c
except ValueError as e:
    print("Error:", e)           # Error: Cannot combine INR and USD