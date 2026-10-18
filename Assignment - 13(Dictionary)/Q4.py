#4. Python Program to Generate a Dictionary that Contains Numbers (between 1 and n) in the from (x, x*x).


n = 7

di = {}
for x in range(1,n+1):
    di[x] = x*x

print(di)    