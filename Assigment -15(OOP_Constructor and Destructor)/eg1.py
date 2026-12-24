#1. Create a class Book with members as bid,bname,price and author.Add following methods:
#a. Constructor (Support both parameterized and parameterless)
#b. Destructor
#c. ShowBook


# Constructor
class Book:
    def __init__(self, bid, bname, price):
        self.bid = bid
        self.bname = bname
        self.price = price
        
 #Destructor   
    def __del__(self):
        print("Book Object Destroy")

 #ShowBook
    def ShowBook(self):
        print(f"bid={self.bid} \t bname={self.bname} \t price={self.price}")


# Paramterless constructor
#b1 = Book()
#b1.ShowBook()

print("--------------")

# Parameterized constructor
b2 = Book(101, 'Python', 700)
b2.ShowBook()