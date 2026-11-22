def outerfun():
    print("I am in outer function")
    def innerfun():
       print("Hello")
    return innerfun
x = outerfun()
print("++++++++++++")
x()



def outerfun():
    name='Fristbit Solution'
    def innerfun():
       print("name")
    return innerfun
x = outerfun()
print("++++++++++++")
x()
