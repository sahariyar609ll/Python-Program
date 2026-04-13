# formula ************************expresions for item in list*****************************
# def squre(x):
#     result = x*x
#     print(result)
# squre(2)
num = {1,2,3,4,5}
# result = list(filter(lambda x : x%2==0,num))
# print(result)
result = [x for x in num if x%2==0]
print(result)


num = {1,2,3,4,5}
result = [x*x for x in num]
print(result)