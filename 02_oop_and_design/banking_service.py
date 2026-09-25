"""
Enterprise OOP: Encapsulation, Abstract Base Classes, and Polymorphism
"""
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, msg: str) -> None:
        pass

class ConsoleNotifier(Notifier):
    def send(self, msg: str) -> None:
        print(f"[SYSTEM ALERT] {msg}")

class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        self._balance = max(0.0, initial_balance)

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float):
        if amount > 0:
            self._balance += amount

    def withdraw(self, amount: float) -> bool:
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False

    def __str__(self):
        return f"BankAccount(Owner='{self.owner}', Balance=${self._balance:,.2f})"

if __name__ == "__main__":
    acc = BankAccount("Sadeepa Lakshan", 1500.0)
    acc.deposit(500.0)
    acc.withdraw(200.0)
    ConsoleNotifier().send(str(acc))
