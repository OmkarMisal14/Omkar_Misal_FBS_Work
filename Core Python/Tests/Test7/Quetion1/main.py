# 1. Using Modules concept
# Create a class to store book details (bid, name, price and author).
# Write a menu driven program with following options:
# a. Add Book
# b. Delete book by id
# c. Display all books
# d. Search book by id
# Use dictionary to store all information.
from functions import BookStore
while True:
    try: 
        print("1. For add new Book.")
        print("2. For Delete book by Id")
        print("3. For Display all the books.")
        print("4. For Search book by id.")
        print("5. For Exit...")
        inp = int(input("Enter your choice: "))
        if inp ==1:
            print("Enter Book Details.")
            id = int(input("Enter book id: "))
            name = input("Enter book name: ")
            price = float(input("Enter book price"))
            author = input("Enter author of the book.")
            obj = BookStore(id, name, price, author)
            if id not in BookStore.dict:
                BookStore.dict[id] = obj
                print("New book added successfully")
            else: 
                print("Book with this id is already added.")
        elif inp ==2:
            id = int(input("Enter the id of a book you want to delete: "))
            if id in BookStore.dict:
                BookStore.dict.pop(id, 0)
                print(f"Book with Id {id} deleted successfully")
            else:
                print(f"Book with Id {id} does not found.")
        elif inp == 3:
            BookStore.display()

        elif inp ==4:
            id = int(input("Enter the id of the book you want to search: "))
            obj = BookStore.dict.get(id)
            if obj:
                print(obj.__dict__)
            else:
                print("Book with this id not found")
        if inp == 5:
            print("Thank you !!!")
            break 
    except Exception as e:
        print(e)