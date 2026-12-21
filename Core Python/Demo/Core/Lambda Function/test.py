from functools import reduce
data = [1,2,3,4,5,6]
# print(reduce(lambda x, y: x+y, data))
m = list(map(lambda x, y: x+y, data))
for i in m:
    print(i)