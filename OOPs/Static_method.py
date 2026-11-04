#  Static Method

class Student:
  collageName = "FBS"
  @staticmethod
  def greet():
    print(f"Well Come to {Student.collageName}")

  def __init__(self, RollNo, Name, Marks):
    self.RollNo = RollNo
    self.Name = Name
    self.Marks = Marks
     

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

  def setCollegeName(student, CollegeName):
    student.collegeName = CollegeName

  def display(self):
    print(f'RollNo = {self.RollNo} \t Name = {self.Name} \t marks = {self.Marks} \t collageName = {Student.collageName}')

    

#Creat Object
s1=Student(101,'rohini', 550)
s2=Student(102,'Ankita', 445)
s3=Student(103,'Vanshika', 375)
s4=Student(104,'Kartik', 620)

s1.display()
print(Student.collageName)

#Static method
Student.greet()
             
