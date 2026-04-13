text =  input("Enter a text : ")
numberofletter = 0
numberofword = 0
numberofdigit = 0
for x in text :
    if(x >= 'a' and x <= 'z'):
        x = x.split()
        numberofletter = numberofletter + 1
    elif(x == ' '):
        numberofword = numberofword + 1
    elif(x >= '0' and x <= '9'):
        numberofdigit = numberofdigit + 1
print("Number of Letter : ",numberofletter)
print("Number of Word : ",numberofword + 1)
print("Number of Digit : ",numberofdigit)