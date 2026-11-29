def demo():
    for i in range(1, 11):
        yield i
d = demo()
print(next(d))
print(next(d))
print(next(d))
print(next(d))

#  ! Proof of concept
import sys
lii = [i for i in range(1, 100000)]
l2 = (i for i in range(1, 100000))
print(sys.getsizeof(lii))
print(sys.getsizeof(l2))