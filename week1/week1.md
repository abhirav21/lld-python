Day 1: Classes and instances

Watch: Corey Schafer, "Python OOP Tutorial" parts 1 (Classes and Instances) and 2 (Class Variables).

Do: In day1_bank.py, write a BankAccount class with:

instance attributes: owner and balance
methods: deposit(amount) and withdraw(amount). A withdrawal should raise a ValueError if the balance is too low.
a class variable interest_rate = 0.04, and a class variable total_accounts that goes up by 1 every time an account is created

Check yourself: If you change BankAccount.interest_rate, does every account see the new rate? What if you set acc1.interest_rate = 0.1? Run both and explain the difference.

Day 2: Class methods, static methods and inheritance

Watch: Corey parts 3 (classmethods and staticmethods) and 4 (Inheritance).

Do: In day2_accounts.py:

Add @classmethod from_string(cls, "Rahul-5000") to create an account from a string.
Add @staticmethod is_valid_amount(amount).
Create SavingsAccount(BankAccount), which has a minimum balance of 1000, and CurrentAccount(BankAccount), which allows an overdraft down to -5000. Both should override withdraw and call super() where it makes sense.

Check yourself: Explain in one line each when you'd use @classmethod and when you'd use @staticmethod.

Day 3: Dunder methods and properties

Watch: Corey parts 5 (Special/Magic/Dunder Methods) and 6 (Property Decorators).

Do: In day3_money.py:

Write a Money class with amount and currency. Implement __repr__, __str__, __eq__, __add__ (raise an error if the currencies differ) and __lt__.
In BankAccount, make balance a read-only @property so acc.balance = 999 fails and the only way to change it is through deposit or withdraw. This is encapsulation.
Day 4: Modern Python tools for LLD

Read: Real Python articles (or similar) on dataclasses, enum and type hints. Search for "Real Python dataclasses" and "Real Python enum".

Do: In day4_models.py:

class BookStatus(Enum) with the values AVAILABLE, BORROWED and LOST
@dataclass class Book with isbn: str, title: str, author: str and status: BookStatus = BookStatus.AVAILABLE
@dataclass class Member with member_id: str, name: str and borrowed: list[Book]. Use field(default_factory=list), and find out why you can't just write = [].
Add type hints to everything.
Day 5: Abstract classes and composition vs inheritance

Read: The Python docs page for the abc module (short), plus any article on "composition over inheritance Python".

Do: In day5_payments.py:

class PaymentMethod(ABC) with @abstractmethod pay(amount) -> bool
three subclasses: UPIPayment, CardPayment and CashPayment
try to create PaymentMethod() directly and see the error
class Order that has a PaymentMethod (composition) and calls self.payment.pay(total). Swap the payment type without changing Order.

You've just written the Strategy pattern, before learning its name.

Check yourself: Why is "Order has a PaymentMethod" better than "UPIOrder is an Order"?

Day 6: Mini project — Library Management System (about 2 hours)

Put it in a folder week1/library/ with models.py, services.py and main.py.

Requirements

Add books and register members.
A member can borrow a book only if it's AVAILABLE, and can hold at most 3 books at once.
Return a book. If it's more than 14 days late, charge a fine of ₹10 per day. Use datetime.
Search books by title or author.
Show the books a member currently has.
Handle invalid actions (borrowing a borrowed book, returning a book you don't have) with clear error messages, not crashes.

Rules: Use dataclasses for the models, keep the logic in a LibraryService class, and let main.py only create objects and call the service.

Twist (after it works): "Premium members can borrow 5 books and pay half the fine." How many lines did you have to change? If it was a lot, think about how an abstract MembershipType would have helped.

Day 7: Review and revision
Re-read your week's code and clean up names.
Answer these out loud, as if in an interview:
What are the four pillars of OOP? Give a Python example of each from your own code.
What's the difference between inheritance and composition, and when would you use each?
Why use @dataclass and Enum instead of plain classes and strings?
What does ABC give you that a normal base class doesn't?
Send me your Library code (paste it or upload the files). I'll review it the way an interviewer would.

Done with week 1 when you can build the Library system from scratch, without looking anything up, in about 90 minutes.