from threading import Thread
class Bank:
    bal = 1000
    def checkBalance(self):
        print("Your Balance is", self.bal)

    def withdrawn(self,amt):
        if amt>self.bal:
            print("Insuficient Balance")
            return
        else:
            self.bal = self.bal-amt
            print("Withdrawn successfull")

# checkBalance()
# withdrawn(20000 )

c1 = Bank()
t2 = Thread(target=c1.withdrawn, args=(700,))
t1 = Thread(target=c1.withdrawn, args=(500,))

t1.start()
t2.start()
t2.join()

print("Final Balance:", Bank.bal)