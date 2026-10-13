#13. Python Program to count number of digits and letters in a string.

str = 'Ankita13'

letters = 0
digits = 0

for char in str:
    if char.isdigit():
        digits = digits + 1
    elif char.isalpha():
        letters = letters + 1

print('Number of digits:', digits)            
print('Number of letters:', letters)