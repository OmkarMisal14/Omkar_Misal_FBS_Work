# f = open("abc.txt", 'r')#Here abc.txt is path and r is representing the mode 
# d = f.read()#Returns all the lines
# print(d)
# d = f.readline()#returns only single line 
# print(d)
# d = f.readlines() # returs all the lines in the form of list
# print(d)
# f.close()

# f = open("writeFile.txt", 'w')
# f.write("I am from kolhapur")
# f.writelines(["Currently residing in pune\n", "And learning about DS(Data Science)"])

# f = open("writeFile.txt", 'a')
# f.write("\nThis is the new line added using append ")

try:
    with open("abc.txt", 'r') as f:
        print(f.read())
except Exception as e:
    print(e)
