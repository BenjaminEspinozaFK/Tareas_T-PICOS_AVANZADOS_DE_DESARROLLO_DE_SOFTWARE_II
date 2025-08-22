# Refactorizado OCP
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float):
        pass

class Cash(PaymentMethod):
    def pay(self, amount: float):
        print(f"Efectivo: {amount}")

class Card(PaymentMethod):
    def pay(self, amount: float):
        print(f"Tarjeta: {amount}")

class Transfer(PaymentMethod):
    def pay(self, amount: float):
        print(f"Transferencia: {amount}")

class PaymentProcessor:
    def process(self, method: PaymentMethod, amount: float):
        method.pay(amount)

if __name__ == "__main__":
    processor = PaymentProcessor()
    processor.process(Card(), 100.0)
