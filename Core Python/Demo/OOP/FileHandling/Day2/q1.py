import pickle
class Student:
    def __init__(self, id, name, marks):
        self.id = id
        self.name=name
        self.marks = marks
    def display(self): 
        print(f"Id: {self.id}  Name: {self.name}  Marks: {self.marks}")
    def __str__(self):
        return f"Id: {self.id} \t Name: {self.name}\t  Marks: {self.marks}"
    def addStudent(self):
        with open("abc.txt", 'a+') as f:
            if f.tell() ==0:
                raj = "Name"
                f.write(f"Jello {self.name}")
            else:
                raj = "Name"
                f.write(f"\nJello {self.name}")

s1 = Student(1,"raj", 44)
s2 = Student(2, "Virat", 85)
# with open("abc.txt", 'a+') as f:
#     f.write(f"{s1}")
# ! Single Insertion
# with open("abc.dat",'ab')as f:
#     pickle.dump(s1, f)
#     pickle.dump(s2, f)
# with open("abc.dat", 'rb+')as f:
#     d = pickle.load(f)
#     d.display()
#     d = pickle.load(f)
#     d.display()
# ! Multiple Insertion(Not Sure(By Me))
with open("abc.dat", 'wb+') as f:
    li = [str(s1), str(s2)]
    pickle.dump(li,f)
    f.seek(0)
    d = pickle.load(f)
    # print(d)
    for i in d:
        print(i)