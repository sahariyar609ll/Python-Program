from abc import ABC, abstractmethod
class sape:
    def __init__(self,base,height):
        self.base = base
        self.height = height
    @abstractmethod
    def area(ABC):
        pass

class Trangle(sape):
    def area(self):
        result = self.base * self.height
        print("Area of Trangle : ",result)
        
class Rectrangle(sape):
    def area(self):
        result = 0.5 * self.base * self.height
        print("Area of Rectrangle : ",result)

t1 = Trangle(20,30)
t1.area()
r1 = Rectrangle(20,30)
r1.area()
        