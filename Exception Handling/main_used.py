from UserdefineExcep import FbsException
def ShowEmp(id,name,age):
    try:
        if not(age > 18 and age < 79):
            raise FbsException(age)
    except Exception as e:
        print(e)   
    print(f'Id = {id} \t Name = {name} \t Age = {age}')
        
id = input("Enter Emp Id")
name = input("Enter Emp Name")
age = int(input("Enter Emp age"))
ShowEmp(id,name,age)    


# agr age 79 se upr hogi to userdefineExcep file me se STR method show hogi..
# our age 79 se kam hogi to STR meyhod show nhi karegi
