class Student:
  collageName = "FBS"          # Static variable
  def __init__(self, RollNo, Name, Class, Marks):
    self.RollNo = RollNo
    self.Name = Name
    self.Class = Class
    self.Marks = Marks
     

  def getStudentID(self):
       return self.RollNo
  def setRollNo(self,RollNo):
       self.RollNo = RollNo 

  def getName(self):
       return self.Name
  def setName(self,Name):
       self.Name = Name

  def getClass(self):
       return self.Class
  def setClass(self,Class):
       self.Class = Class
       
  def getMarks(self):
       return self.Marks
  def setsal(self,Marks):
       self.Marks=Marks

  def setCollegeName(student, CollegeName):
       student.collegeName = CollegeName

  def display(self):
      print(f'RollNo = {self.RollNo} \t Name = {self.Name} \t marks = {self.Marks} \t collageName = {Student.collageName}')


 #Creat Object
s1=Student(101, 'rohini', 'Python', 550, 'FBS')
             
s1.display()
print(Student.collageName)

#Static method
Student.greet()
             
 