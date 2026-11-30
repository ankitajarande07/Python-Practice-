from UserdefineExcep import FbsException
try:
    age = int(input("Enter the age"))
    if(age<18):
        raise FbsException("Not eligible...")

except ValueError as v:
    print(v)
    
except Exception as e:
    print(e)
    print("You are eligible...")        

