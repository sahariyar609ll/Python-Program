try :
     list = [10,0,30]
     result = list[0] / list[3]
     print(result)
     print("Done")
except ZeroDivisionError :
     print("Dividing zero in not possible")
except IndexError:
     print("Index Error")
     print("Success")
finally:
     print("Sahariyar Prince")