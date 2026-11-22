import sys 

lst = [i for i in range (100000)]

# Use Generator
gen = (i for i in range(100000))


print(sys.getsizeof(lst))
print(sys.getsizeof(gen))

