from abc import ABC, abstractmethod

class Emp(ABC):
   def __init__(self,id,name,sal):
     self.id=id
     self.name=name
     self.sal=sal
   @abstractmethod
   def calSal(self):
      pass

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
   def __init__(self, id, name, sal, com):
      super().__init__(id, name, sal)
      self.__com = com

   def calSal(self):
      finalSal=self.getsal()+self.__com
      print(f'Salary = {finalSal}')         


h1 = Hr(12, 'Virat', 25600, 500)

h1.display()
h1.calSal()