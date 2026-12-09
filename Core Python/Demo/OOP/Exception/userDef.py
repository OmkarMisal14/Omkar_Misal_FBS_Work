class AgeErr(Exception):
    def __init__(self, age):
        self.age = age
    def __str__(self):
        return f"You age {self.age} is invalid for codding"