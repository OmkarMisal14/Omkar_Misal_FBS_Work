# f = open("abc.txt", 'r+')
# print(f.read())
# print(f.tell())
# f.seek(4)
# print(f.tell())

# f.write("KKR")
# f.write("\nHello this is from r+")

with open("abcd.txt", "w+") as f:
    f.writelines(["I am good in java", "\nI am good in DSA"])
    print(f.tell())
    f.seek(0)
    print(f.tell())
    print(f.read())