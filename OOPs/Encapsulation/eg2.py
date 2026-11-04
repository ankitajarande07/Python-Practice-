#Student:

class Stu:
   def __init__(self,name, rollno,course):
     self.name=name
     self.rollno=rollno
     self.course=course
     
   def getname(self):
      return self.name
   def setname(self,name):
      self.name=name

   def getrollno(self):
      return self.rollno
   def setrollno(self,rollno):
      self.rollno=rollno

   def getcourse(self):
      return self.course
   def setcourse(self,course):
      self.course=course


#Encapsulation method
   def calsal(self):
      print(f'stu course = {self.course}')     
      
   def display(self):
      print(f'name={self.name} \t rollno={self.rollno} \t course={self.course}')

# Create object      
s1=Stu('Sachin', 23, 'Python')
s2=Stu('Rohit', 25, 'Data Science')
s3=Stu('Virat', 27, 'Java') 

# using geter
#print(s1.getName())
print(s3.getrollno())

# using seter
#s1.setname('Virat')
s3.setrollno('36')

# display details
#s1.display()
s3.display()