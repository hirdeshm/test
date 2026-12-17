

class Payment:
      balance=100
      def pay(self,amount):
          self.balance-=amount
          print(type(self)," Called!!")
          print("left",self.balance)



class CardsPay(Payment):
      balance=100
      def pay(self,amount):
          self.balance-=amount
          print(type(self)," Called!!")
          print("left",self.balance)

     

class Upi(Payment):
      balance=100
      def pay(self,amount):
           self.balance-=amount
           print(type(self)," Called!!")
           print("left",self.balance)



class Net_banking(Payment):
       balance=100
       def pay(self,amount):
            self.balance-=amount
            print(type(self)," Called!!")
            print("left",self.balance)




class Wallet(Payment):
        balance=100
        def pay(self,amount):
            self.balance-=amount
            print(type(self)," Called!!")
            print("left",self.balance)

class PaymentProcesor():
        p1=Payment()
        def payment_process(self,pmethod,amount):
              self.p1=pmethod
              self.p1.pay(amount)
              
c1=PaymentProcesor()
c1.payment_process(Upi(),20)