file = open("student.txt","r+")
for line in file:
    print(line)
text = file.readlines()
size = len(text)
# print(text)
# text = file.readlines()
# print(text)
# print(size)



file.close