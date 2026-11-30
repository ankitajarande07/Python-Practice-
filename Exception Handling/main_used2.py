from UserdefineExcep2 import AnkitaException
def ShowStudent(id, name, num):
    try:
        if not(num > 22 and num < 70):
            raise AnkitaException(num)
    except Exception as e:
        print(e)
    print(f'Id = {id} \t Name = {name} \t Num = {num}')

id = input("Enter the Student Id")
name = input("Enter the Student Name")
num = int(input("Enter the Student num"))
ShowStudent(id,name,num)            