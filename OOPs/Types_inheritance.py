
# Singal level,Multi-level,Multiple level,Hybrid level,HierarchicalInheritance

# Single level inheritance:
class Animal:
    def __init__(self,name,color,age):
        self.name = name
        self.color = color
        self.age = age

    def display(self):
        print(f"Name={self.name} \t Color={self.color} \t age={self.age}")

class Dog(Animal):
    def __init__(self,name,color,age):
        super().__init__(name,color,age)  

d1 = Dog('Rani','Black',3)
d1.display()                  



# Multi-level inheritance:
class Animal:
    def __init__(self,name,color,age):
        self.name = name
        self.color = color
        self.age = age

    def display(self):
        print(f"Name={self.name} \t Color={self.color} \t age={self.age}")

class Dog(Animal):
    def __init__(self,name,color,age):
        super().__init__(name,color,age)  

class Cat(Animal):
    def __init__(self,name,color,age):
        super().__init__(name,color,age)  

d1 = Dog('Rani','Black',3)
d1.display()           

c1 = Cat('Mani', 'White', 2)
c1.display()



# Mupltipal-level inheritance:
class MecStudent:
    def __init__(self,workshoop):
        self.workshoop = workshoop
    def display(self):
        print('I am from MecStudent...')    

class EntcStudent:
    def __init__(self,lab):
        self.lab = lab
    def display(self):
        print('I am from EntcStudent...')    

class MectronixStudent(MecStudent,EntcStudent):
    def __init__(self,abc,lab):
        super().__init__(lab)
        self.abc=abc
        print(self.abc)

m = MectronixStudent(lab='Vivekanad Lab', abc='Yes')
m.display()



