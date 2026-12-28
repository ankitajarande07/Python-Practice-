#3.  Create a class Shirt with members as sid,sname,type(formal etc), price and
#    size(small,large etc) .Add following methods:
#    j. Constructor (Support both parameterized and parameterless)
#    k. Destructor
#    l. ShowBook
#    m. For each size of shirt price should change by 10%.
#    (eg. If 1000 is price then small price = 1000, medium = 1100,large=1200 and xlarge=1300) Use static concept.



class Shirt:

    # Static variable (common for all objects)
    size_price = {
        "small": 0,
        "medium": 10,
        "large": 20,
        "xlarge": 30
    }

    # Parameterized and parameterless constructor
    def __init__(self, sid=0, sname="Not Given",
                 type="Not Given", price=0, size="small"):

        self.sid = sid
        self.sname = sname
        self.type = type
        self.price = price
        self.size = size.lower()

    # Display shirt details
    def ShowBook(self):

        if self.size in Shirt.size_price:
            percentage = Shirt.size_price[self.size]

            final_price = self.price + (self.price * percentage / 100)

            print("\n----- Shirt Details -----")
            print("Shirt ID:", self.sid)
            print("Shirt Name:", self.sname)
            print("Shirt Type:", self.type)
            print("Shirt Size:", self.size)
            print("Original Price:", self.price)
            print("Final Price:", final_price)

        else:
            print("Invalid Size!")

    # Destructor
    def __del__(self):
        print("Shirt object destroyed")


# Creating objects using parameterized constructor
s1 = Shirt(101, "Formal Shirt", "Formal", 1000, "small")
s2 = Shirt(102, "Casual Shirt", "Casual", 1000, "medium")
s3 = Shirt(103, "Office Shirt", "Formal", 1000, "large")
s4 = Shirt(104, "Party Shirt", "Casual", 1000, "xlarge")

# Display details
s1.ShowBook()
s2.ShowBook()
s3.ShowBook()
s4.ShowBook()

# Parameterless constructor
s5 = Shirt()
s5.ShowBook()
