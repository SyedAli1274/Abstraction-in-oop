# 🏧 Simple ATM System Using Python (OOP & Abstraction)

This project demonstrates a simple ATM system using **Python's Object-Oriented Programming (OOP)** concepts, specifically **Abstract Base Classes (ABC)** and **Inheritance**.

---

## 📌 Features
- Abstract Base Class `ATM` defines the required interface.
- Concrete Class `MyBank` implements the ATM functionality.
- Allows checking account balance and withdrawing money.

---

## 📁 Code Explanation

### 1. Importing ABC Tools
```python
from abc import ABC, abstractmethod
```
- `ABC`: Abstract Base Class from Python's `abc` module.
- `abstractmethod`: Ensures child classes implement these methods.

---

### 2. ATM Abstract Class
```python
class ATM(ABC):
    @abstractmethod
    def with_draw(self, amount: float):
        pass

    @abstractmethod
    def check_balance(self):
        pass
```
- Abstract class cannot be instantiated.
- Defines the structure for `with_draw` and `check_balance` methods.

---

### 3. MyBank Class (Inherits from ATM)
```python
class MyBank(ATM):
    def __init__(self, balance):
        self.balance = balance
```
- Initializes the account with a starting balance.

#### with_draw method
```python
def with_draw(self, amount):
    if amount <= self.balance:
        self.balance -= amount
        print(f"{amount} withdraw successfully!")
    else:
        print("Insufficient balance.")
```

#### check_balance method
```python
def check_balance(self):
    print(f"Your current balance is {self.balance}.")
```

---

### 4. Creating and Using an Object
```python
user1 = MyBank(1000)
user1.check_balance()         # Output: Your current balance is 1000

user1.with_draw(200)         # Output: 200 withdraw successfully!
user1.check_balance()        # Output: Your current balance is 800
```

---

## ✅ Summary
- Demonstrates **Abstraction**, **Inheritance**, and **Polymorphism**.
- `ATM` sets the rules.
- `MyBank` provides actual implementation.
- Clean and extensible structure for a banking system.

---

# 🏧 Simple ATM System Using Python (OOP & Abstraction)

This project demonstrates a simple ATM system using **Python's Object-Oriented Programming (OOP)** concepts, specifically **Abstract Base Classes (ABC)** and **Inheritance**.

---

## 📌 Features
- Abstract Base Class `ATM` defines the required interface.
- Concrete Class `MyBank` implements the ATM functionality.
- Allows checking account balance and withdrawing money.

---

## 📁 Code Explanation

### 1. Importing ABC Tools
```python
from abc import ABC, abstractmethod
```
- `ABC`: Abstract Base Class from Python's `abc` module.
- `abstractmethod`: Ensures child classes implement these methods.

---

### 2. ATM Abstract Class
```python
class ATM(ABC):
    @abstractmethod
    def with_draw(self, amount: float):
        pass

    @abstractmethod
    def check_balance(self):
        pass
```
- Abstract class cannot be instantiated.
- Defines the structure for `with_draw` and `check_balance` methods.

---

### 3. MyBank Class (Inherits from ATM)
```python
class MyBank(ATM):
    def __init__(self, balance):
        self.balance = balance
```
- Initializes the account with a starting balance.

#### with_draw method
```python
def with_draw(self, amount):
    if amount <= self.balance:
        self.balance -= amount
        print(f"{amount} withdraw successfully!")
    else:
        print("Insufficient balance.")
```

#### check_balance method
```python
def check_balance(self):
    print(f"Your current balance is {self.balance}.")
```

---

### 4. Creating and Using an Object
```python
user1 = MyBank(1000)
user1.check_balance()         # Output: Your current balance is 1000

user1.with_draw(200)         # Output: 200 withdraw successfully!
user1.check_balance()        # Output: Your current balance is 800
```

---

## ✅ Summary
- Demonstrates **Abstraction**, **Inheritance**, and **Polymorphism**.
- `ATM` sets the rules.
- `MyBank` provides actual implementation.
- Clean and extensible structure for a banking system.

---
