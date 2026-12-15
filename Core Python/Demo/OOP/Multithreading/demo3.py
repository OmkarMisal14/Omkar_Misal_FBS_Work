from threading import Thread,Lock
class Bank:
    bal = 1000
    lock =Lock()
    def checkBalance(self):
        print("Your Balance is", Bank.bal)

    def withdrawn(self,amt):
        Bank.lock.acquire()
        if amt>Bank.bal:
            print("Insuficient Balance")
        else:
            print("Processing withdrawl of", amt)
            Bank.bal = Bank.bal-amt
            print("Withdrawn successfull")
        Bank.lock.release()
# checkBalance()
# withdrawn(20000 )

c1 = Bank()
t2 = Thread(target=c1.withdrawn, args=(700,))
t1 = Thread(target=c1.withdrawn, args=(500,))

t1.start()
t2.start()
t1.join()
t2.join()

print("Final Balance:", Bank.bal)