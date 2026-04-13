class sape:
    def __init__(self,dim1,dim2):
        self.dim1 = dim1
        self.dim2 = dim2
    def area():
        print("I am area mathod in sape class")

class Trangle(sape):
    def area(self):
        result = 0.5 * self.dim1 * self.dim2
        print("Area of Trangle : ",result)

class Rectrangle(sape):
    def area(self):
        result = self.dim1 * self.dim2
        print("Area of Rectrangle : ",result)

t1 = Trangle(20,30)
t1.area()
t2 = Rectrangle(20,30)
t2.area()
    
        
        