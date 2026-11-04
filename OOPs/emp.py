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

#STR Method
   def __str__(self):
      print(f'id = {self.id} \t name = {self.name} \t sal = {self.sal}')


       
class Hr(Emp):      
   def __init__(self, id, name, sal, commision):
      super().__init__(id,name,sal)
      self.com = commision
   def getcom(self):
      return self.com
   def setcom(self,com):
      self.com=com
   def display(self):
      print(f'com={self.com}', end='\t')
      return super().display()

# STR Method
   def __str__(self):
      return super().__str__() + (f'com = {self.com}')

class Dev(Emp):      
   #position='Devloper'
   def __init__(self,id,name,sal,insentive):
      super().__init__(id,name,sal)
      self.insentive=insentive
   
                 
# Create object      
e1=Emp(101,'Sachin', 20000)
e2=Emp(102,'Rohit',9500)
e3=Emp(18,'Aadinth', 25000) 
h1=Hr(18, 'Virat', 50000, 500)
#d1=Dev(11, 'Ankita', 3000, )

# using geter
#print(e1.getName())
#print(e3.getsal())

# using seter
#e1.setname('Virat')

# display details
#e1.display()
#e3.display()      
h1.display()         
      