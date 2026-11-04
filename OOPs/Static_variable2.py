#  Create one class of BusDriver:

class BusDriver:
    DepoName = "Pune Depo"

    def __init__(self, DriverName, BusNo, Salary):
        self.DriverName = DriverName
        self.BusNo = BusNo
        self.Salary = Salary

    def display(self):
        print(f"DriverName:{self.DriverName} \t BusNo:{self.BusNo} \t Salary:{self.Salary} \t depoName:{self.DepoName}") 


d1 = BusDriver("Kartik Mahajan", "MH-26-B-25001", 35000)        

d1.display()    