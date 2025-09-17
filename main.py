from abc import ABC, abstractmethod

class ATM(ABC):
    @abstractmethod
    def with_draw(self, amount: float):
        pass

    @abstractmethod
    def check_balance(self):
        pass

class MyBank(ATM):
    def __init__(self, balance):
        self.balance = balance

    def with_draw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdraw successfully!")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print(f"Your current balance is {self.balance}.")


user1 = MyBank(1000)
user1.check_balance()

user1.with_draw(200)
user1.check_balance()