# Inbulid Exception.....

num1 = int(input('Enter the number1'))
num2 = int(input('Enter the number2'))

try:
    print('Division',num1 // num2)
    no = int(input('Enter the number'))
    print('You no = (no)')
    li = [12,10]
    print(li[1])
except ZeroDivisionError as z: 
    print(z)
    #print('Specilizad')
    print('Denomenetor mai zero nahi ho sakta..')
except ValueError as v:
    print(v)
    print('Plese enter number in int')
except IndexError as i:
    print(i)
    print('I am in index error')
except Exception as e:
    print(e)
    print('Generlize') 
else:
    print('All good...')
finally:
    print('I am in finally block..')                
