def decorator(fun):
    print("I am in decorator")
    def wrapper():
        print("Befor function call")
        fun()
        print("After function call")
    return wrapper

#def fun():
#    print("I am from function")
#x = decorator(fun)
#x()        

@decorator
def fun():
    print("I am from function")
fun()    