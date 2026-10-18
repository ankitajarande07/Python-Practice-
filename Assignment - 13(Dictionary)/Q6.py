#6. Python Program to Multiply All the Items in a Dictionary

di = {'a':5, 'b':2, 'c':7, 'd':1}

result =1                         

for value in di.values():
    result = result*value           # 5*2*7*1=70

print('multiply all items',result)