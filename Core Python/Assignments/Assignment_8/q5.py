# 5. Sum of all prime numbers between 1 to n.
def primeNumSum(n):
    sum = 0
    for i in range(2, n+1):
        isPrime = 0
        for j in range(2, i//2+1):
            if i%j ==0:
                isPrime+=1
                break
            
        if isPrime == 0:
            sum +=i
    print(f"Addition of prime numbers from 1 to {n} is {sum}")

n = int(input("Enter value of n: "))
primeNumSum(n)