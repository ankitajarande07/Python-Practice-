#12. Python Program to count number of lowercase characters in a string.

str = 'Python'
count = 0

for char in str:
    if char.islower():
        count = count + 1

print('Number of lowercase characters:', count)        

