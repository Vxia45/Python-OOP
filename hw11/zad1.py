from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(amount):
        pass

class Paypal(PaymentMethod):
    def pay(self):
        print("Pay with paypal")

class CreditCard(PaymentMethod):
    def pay(self):
        print("Pay with credit card")

cc = CreditCard()
pp = Paypal()

cc.pay()
pp.pay()