def decorator(fun):
    def wrapper(*args):
        print("Befor function call")
        fun(*args)
        print("After function call")
    return wrapper

@decorator
def add(a,b):
    print(f"Addition:{a+b}")

@decorator
def sub(a,b):
    print(f"Substraction:{a-b}")

@decorator
def logIn():
    print("I am in log In")

x = int(input("Enter the number1"))
y = int(input("Enter the number2"))

add(x,y)
print("+++++++++++++++++")
sub(x,y)
print("+++++++++++++++++")
logIn()
