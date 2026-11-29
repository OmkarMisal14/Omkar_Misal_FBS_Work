# * Traditional way 
dict = {}
for i in range(1, 12):
    dict[i]=i**2

print(dict)

# ! Comprehension way 
newD = {i:i**2 for i in range(1,12)}
print(newD)
