import re
# a = "Hi \nPython"
# if re.search(r"Python", a):
#     print("Found")
# else:
#     print("Not found")

# text = "I am from 12345 java batch 34to59"
# var = re.findall("[0-9]", text)
# var1 = re.findall("[a-z]", text)
# print(var1)
# print(var)

# text = "abnc efag adv"
# print(re.findall("a.", text))
# print(re.findall("a..c", text))


# ! 2. ^
# text = "hi I am good hi you are okay"
# print(re.search("^hi.", text))
# print(re.findall("^hi.{3}", text))

# print(re.findall("okay$", text)) # For checking the ending of sentence


# text = "a aa aaaaaa aaaaaaaaaa"
# t1 = "aa bdd"
# print(re.findall("a*", t1))
# print(re.findall("a+", text))

# text = "sfhsofpdhsdgsiodu2y349857389sdghs_ksda.-$@"
# print(re.findall(r"\d", text)) #prints only numeric values
# print(re.findall(r"\D", text)) # prints only characters except numeric values
# print(re.findall(r"\w", text)) # Prints only alfa numeric values
# print(re.findall(r"\W", text)) # Prints only symbols

# text = "aaa aaaaa aabc aaa aab"
# print(re.findall("a{3}", text))

# !Mobile number validation
# no = input("Enter  number: ")
# if re.match(r"^[789]\d{9}$", no):
#     print("Valid")
# else:
#     print("INvalid ")

# ! Email validation
# email = input("Enter mail: ")
# if re.match(r"^\w+@\w+\.\w+$", email):
#     print("Mail is valid")
# else: 
#     print("Mail not valid ")