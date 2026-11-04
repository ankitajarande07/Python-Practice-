class Emp:
   def __init__(self,id,name,sal):
     self.__id=id
     self.__name=name
     self.__sal=sal

   def getId(self):
      return self.__id
   def setID(self,id):
      self.__id=id

   def getName(self):
      return self.__name
   def setname(self,name):
      self.__name=name  

   def getsal(self):
      return self.__sal
   def setsal(self,sal):
      self.__sal=sal 

   def calsal(self):
      print(f'Emp salary = {self.__sal}')   

   def display(self):
      print(f'id={self.__id} \t name={self.__name} \t sal={self.__sal}')
      

class Hr(Emp):
   def __init__(self, id, name, sal, commision):
      super().__init__(id,name,sal)
      self.__com = commision
   def getcom(self):
      return self.__com
   def setcom(self,com):
      self.__com=com
   def display(self):
      print(f'com={self.__com}', end='\t')
      return super().display()

h1 = Hr(121,'Sachin',3500,325)
h1.display()   

e1 = Emp(101,'Ankita', 40000)
e1.display()         