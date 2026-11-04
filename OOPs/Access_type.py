class Student:
    def __init__(self,rollno,name,marks):
        self.rollno = rollno      #public types
        self._name = name         #protected types
        self.__marks = marks      #private types

    def display(self):
        print(f"roll no = {self.rollno} \t namr = {self._name} \t marks = {self.__marks}")

class EngineerStudent(Student):
    def __init__(self,roll,name,marks,cgpa):
        super().__init__(roll,name,marks)
        self.__cgpa=cgpa  


e = EngineerStudent(15,'Kartik', 45, 9.2)
e.display()

#print(f'Roll no = {e.rollno}')
#print(f'Name = {e._name}')
#print(f'Marks = {e.__marks}')
              