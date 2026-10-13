#5. Python Program to Count the Number of Vowels in a String.

str = 'Python'
count = 0

for char in str:
    if char in 'aeiouAEIOU':
        count = count + 1

print('number of vowels:', count)
