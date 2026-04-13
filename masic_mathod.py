class bike:
    def __init__(self,name,color):
        self.name = name
        self.color = color
    
    def __str__(self):
        return print(f"Name : {self.name}, Color : {self.color}")
    
    def __eq__(self, value):
        return self.name ==  value.name and self.color == value.color
    
    def display(self):
        print(f"Name : {self.name}, Color : {self.color}")

bike1 = bike("Yamaha R15", "Blue")
bike2 = bike("Yamaha R15", "Blue")
# print(str(bike1))
print(bike1 == bike2)