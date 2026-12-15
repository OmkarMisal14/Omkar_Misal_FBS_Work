# WAP to print numbers from 1 to 10 and letters from a to z using multithreading
from threading import Thread
def printNumber():
    for i in range(1, 11):
        print(i)

def printLetters():
    for i in range(97, 123):
        print(chr(i))

s1 = Thread(target=printNumber)
s2 = Thread(target=printLetters)
s1.start()
s2.start()
s1.join()
s2.join()
print("s1: ",  s1.name)
print("s2: ",  s2.name)
s1.name = "Threading1"  #By using .name method we can change the name of the thread as well as print the thread name as below
s2.name = "LetterThread"
print("s1: ",  s1.name)
print("s2: ",  s2.name)