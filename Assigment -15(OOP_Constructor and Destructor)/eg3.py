#3. Create a class Shirt with members as sid,sname,type(formal etc), price and
#   size(small,large etc) .Add following methods:
#   g. Constructor (Support both parameterized and parameterless)
#   h. Destructor
#   i. ShowBook

class Shirt:
    def __init__(self, sid, sname, type, price, size):
        self.sid=sid
        self.sname=sname
        self.type=type
        self.price=price
        self.size=size

    def __del__(self):
        print("Shirt Object Destroy")

    def ShowBook(self):
        print(f"sid={self.sid} \t sname={self.sname} \t type={self.type} \t price={self.price} \t size={self.size}")


# parameterized constructor
s1 = Shirt(101, 'Cotton', 'Formal', 1000, 'Small')
s1.ShowBook()

print("-------------")

# parameterless constructor
#s2 = Shirt()
#s2.ShowBook()