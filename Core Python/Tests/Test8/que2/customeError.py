class CustomeError(Exception):
    def __init__(self, num):
        self.num = num
    def __str__(self):
        return f"The number {self.num} is an negative value"