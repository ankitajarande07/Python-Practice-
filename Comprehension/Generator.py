def gen(n):
    for i in range(1,n+1):
        yield(i)
g = gen(5)
print(next(g))
print('Positive Number')

print(next(g))
print('Negative Number')

print(next(g))
print('primary Number')

print(next(g))
print('Even number')

print(next(g))
print('Odd Number')

