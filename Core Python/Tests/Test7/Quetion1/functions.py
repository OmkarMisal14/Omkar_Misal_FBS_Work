class BookStore:
    dict = {}
    
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author

    @staticmethod
    def display():
        for i,j in BookStore.dict.items():
            print(f"Id: {i}, Name: {j.name}, Price: {j.price}, Author: {j.author}")