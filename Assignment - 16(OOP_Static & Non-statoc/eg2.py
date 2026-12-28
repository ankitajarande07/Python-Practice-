#2.  Create a class Product with members as pid,pname,price and quantity .Add
#    following methods:
#    e. Constructor (Support both parameterized and parameterless)
#    f. Destructor
#    g. ShowBook
#    h. Add static member discount.
#    i. Provide methods for applying discount on price of product.


class Product:
    discount = 10                   #static member

    def __init__(self,pid, pname, price, quantity):          #constructor
        self.pid=pid
        self.pname=pname
        self.price=price
        self.quantity=quantity

    def __del__(self):                      #Destructor
        print("Product object destroy")  

    def ShowBook(self):                    #ShowBook
        print(f"pid={self.pid} \t pname={self.pname} \t price={self.price} \t quantity={self.quantity}")

    def ApplyDiscount(self):             #Apply discount member
        discount_amount = self.price * Product.discount / 100
        final_price = self.price - discount_amount

        print(f'price={self.price} \t discount={self.discount} \t discount_amount={self.discount_amount} \t final_price={self.final_price}')


p1 = Product(101, 'Laptop', 60000, 2)
p1.ShowBook() 
#p1.ApplyDiscount()       

