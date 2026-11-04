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

          
    def display(self):
        print(f'ID={self.id} /t NAME={self.name} /t SAL={self.sal}')

#create object
e1 = Emp(101, 'Sachin', 25000)

#create geter
print(id(e1))

#create seter
e1.display()