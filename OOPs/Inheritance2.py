class Emp:
   Employeecount = 0
   def __init__(self,id,name,sal):
     self.id=id
     self.name=name
     self.sal=sal
     Emp.Employeecount +=1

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

class Dev(Emp):
   position='Devloper'
   def __init__(self,id,name,sal,insentive):
      super().__init__(id,name,sal)
      self.insentive=insentive
   def getinsentive(self):
      return self.insen 
   def setinsentive(self,insentive):
      self.insentive=insentive
   def display(self):   
      print(f'insentive={self.insentive}', end='\t')
      return super().display()
   
# Creat Object
h1=Hr(121, 'Smriti', 212121, 25000)
e1=Emp(101,'Sachin', 20000)
e2=Emp(102,'Tanuja',9500)
e3=Emp(18,'Aadinth', 25000)
e4=Emp(21,'Rohit', 40000)


h1.display()
print(h1.getName())
print(h1.getcom())