books = []
books.append("learn C")
books.append("learn C++")
books.append("learn JavaScript")
print("The top book is : ",books[-1])
books.pop()
print("Now the top book is : ",books[-1])
books.pop()
print("Now the top book is : ",books[-1])
books.pop()
# print(books)
if not books:
    print("No books left")