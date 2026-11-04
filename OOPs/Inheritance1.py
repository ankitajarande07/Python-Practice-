class Student:
  Studentcount = 0
  def __init__(self, RollNo, Name, Marks):
     self.RollNo = RollNo
     self.Name = Name
     self.Marks = Marks
     Student.Studentcount += 1

  def getStudentID(self):
     return self.RollNo
  def setRollNo(self,RollNo):
     self.RollNo = RollNo 

  def getName(self):
     return self.Name
  def setName(self,Name):
    self.Name = Name
       
  def getMarks(self):
     return self.Marks
  def setsal(self,Marks):
     self.Marks=Marks


  def display(self):
     print(f'RollNo = {self.RollNo} \t Name = {self.Name} \t marks = {self.Marks}')

class placedStudent(Student):
   def __init__(self, RollNo, name, marks, sal):
     super().__init__(RollNo, name, marks)
     self.sal = sal

   def display(self):
     print(f"sal = {self.sal} \t", end = " ")
     return super().display()   
    

#Creat Object
s1=Student(101,'rohini', 550)
s2=Student(102,'Ankita', 445)

print(f'{Student.Studentcount}')
s2.display()