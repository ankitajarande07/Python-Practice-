#1.  1. Create a class Book with members as bid,bname,price and author.Add following methods:

#    a. Constructor (Support both parameterized and parameterless)
#    b. Destructor
#    c. ShowBook
#    d. Add static variable count and also maintain count of objects created.

class Book:
    count = 0

    def __init__(self, bid, bname, price, author):
        self.bid = bid
        self.bname = bname
        self.price = price
        self.author = author

        Book.count += 1

    def __del__(self):
        print("Book object destroy")

    def ShowBook(self):
        print(f"bid={self.bid} \t bname={self.bname} \t price={self.price} \t author={self.author}")

    def ShowCount():
        print("Total object create", Book.count)        


b1 = Book(101, "Python", 500, "John")
b1.ShowBook()

Book.ShowCount()


