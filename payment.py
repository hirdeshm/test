class Payment:
    def __init__(self, balance=100):
        self.balance = balance

    def pay(self, amount):
        raise NotImplementedError("Subclass must implement pay()")


class CardsPay(Payment):
    def pay(self, amount):
        self.balance -= amount
        print("Card payment successful")


class Upi(Payment):
    def pay(self, amount):
        self.balance -= amount
        print("UPI payment successful")


class NetBanking(Payment):
    def pay(self, amount):
        self.balance -= amount
        print("Net Banking payment successful")


class Wallet(Payment):
    def pay(self, amount):
        self.balance -= amount
        print("Wallet payment successful")


class PaymentProcessor:
    def payment_process(self, pmethod, amount):
        pmethod.pay(amount)
        print("Remaining balance:", pmethod.balance)


processor = PaymentProcessor()

processor.payment_process(Upi(), 20)
processor.payment_process(Wallet(), 30)
processor.payment_process(CardsPay(), 40)