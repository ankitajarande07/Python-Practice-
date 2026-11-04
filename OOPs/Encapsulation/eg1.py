# Employee:
class Emp:
   def __init__(self,id,name,sal):
     self.id=id
     self.name=name
     self.sal=sal
     
   def getId(self):
      return self.id
   def setID(self,id):
      self.id=id

   def getName(self):
      return self.name
   def setname(self,name):
      self.name=name 

   def getsal(self):
      return self.sal
   def setsal(self,sal):
      self.sal=sal


#Encapsulation method
   def calsal(self):
      print(f'Emp salary = {self.sal}')     
      
   def display(self):
      print(f'id={self.id} \t name={self.name} \t sal={self.sal}')

# Create object      
e1=Emp(101,'Sachin', 20000)
e2=Emp(102,'Rohit',9500)
e3=Emp(18,'Aadinth', 25000) 

# using geter
print(e1.getName())

# using seter
e1.setname('Virat')

# display details
e1.display()