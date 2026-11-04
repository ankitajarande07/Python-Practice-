from abc import ABC, abstractmethod
class Vehical(ABC):
    def __init__(self, name, color, price):
        self.__name = name
        self.__color = color
        self.__price = price
    @abstractmethod
    def brake(self):
        pass

    def getname(self):
        return self.name
    def setname(self,name):
        self.name=name
    
    def getcolor(self):
        return self.color
    def setcolor(self,color):
        self.color=color 
    
    def getprice(self):
        return self.price
    def setprice(self,price):
        self.price=price 

    def __str__(self):
        return(f'name={self.__name} \t color={self.__color} \t price={self.__price}')


class Car(Vehical):
    def __init__(self, name, color, price, seatbealt):
        super().__init__(name, color, price)
        self.__seatbealt=seatbealt

    def brake(self):
        print('This is the drump brake of car') 

    def __str__(self):
        return super().__str__() + (f'seatbelt={self.__seatbealt}')


V = Car('BMW', 'White', 10000000, 4)
V.brake()   
print(V)            
