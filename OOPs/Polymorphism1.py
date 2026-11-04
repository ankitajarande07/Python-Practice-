# Run-time Polymorphism:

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
      
#Encapsulation Method
   def calsal(self):
     finalSal = self.__sal
     print(f'Emp salary = {finalSal}')     
           
   def display(self):
     print(f'id={self.id} \t name={self.name} \t sal={self.sal}')
     
     #STR Method
   def  __str__(self):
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
    
    #Finalsalary
    def calSal(self):
     finalSal = self.__sal+self.__com
     print(f'Final sal of HR = {self.__com}')
      
     
     # STR Method
    def __str__(self):
     return super().__str__() + (f'com = {self.com}')

class Dev(Emp):      
    def __init__(self, id, name, sal, bouns):
     super().__init__(id,name,sal)
     self.bouns = bouns
    def getbouns(self):
     return self.bouns
    def setbouns(self,bouns):
     self.bouns=bouns

    def display(self):
     print(f'bouns={self.bouns}', end='\t')
     return super().display()
    
    #Finalsalary
    def calSal(self):
     finalSal = self.__sal+self.__bouns
     print(f'Final sal of HR = {self.__bouns}')
      
     
     # STR Method
    def __str__(self):
     return super().__str__() + (f'bouns = {self.bouns}')

e1 = Emp(36, 'Ankita', 40000)
e1.display()

h1 =Hr(18, 'Rohini', 50000, 1500)
h1.display()

d1 = Dev(25, 'Vanshika', 35000, 2500)
d1.display()