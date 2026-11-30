# objet create

class FbsException(Exception):
    def __init__(self,age):
        self.age=age
    def __str__(self):
        return f"{self.age} is not eligible.."    
object = FbsException(12)    





