from UserdefineExcep2 import AnkitaException
try:
    num = int(input('Enter the number'))
    if num<22:
        raise AnkitaException('Not Eligible...')
except ValueError as v:
    print(v)
except Exception as e:
    print (e)
print('You are eligible...')     
