#2. Create a class Product with members as pid,pname,price and quantity .Add
#   following methods:
#d. Constructor (Support both parameterized and parameterless)
#e. Destructor
#f. ShowBook

# Constructor 
class Product:
    def __init__(self,pid,pname,price,quantity):
        self.pid=pid
        self.pname=pname
        self.price=price
        self.quantity=quantity


    def __del__(self):
        print("Product Object destroy")


    def ShowBook(self):
        print(f"pid={self.pid} \t pname={self.pname} \t price={self.price} \t quantity={self.quantity}") 

#  parameterized constructor
p1 = Product(101, 'Laptop', 60000, 1)
p1.ShowBook()

print("----------")

# Parameterless constructor
#p2 = Product()
#p2.ShowBook()


