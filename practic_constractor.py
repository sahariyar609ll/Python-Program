class trianage:
    base = ""
    height = ""
    
    def __init__(self,base,height):
        self.base = base
        self.height = height
        
    def area(self):
        print("Area : ",0.5*self.base*self.height)
t1 = trianage(10,20)
t1.area()
t2 = trianage(20,30)
t2.area()