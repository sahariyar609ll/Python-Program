def cal(a,b):
    return a*a + 2*a*b + b*b
print(cal(2,3))

#lambda Function
a = ((lambda a,b : a*a + 2*a*b + b*b) (2,3))
print(a)