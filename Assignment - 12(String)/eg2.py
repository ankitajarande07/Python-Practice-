#2. Python Program to Remove the nth Index Character from a Non-Empty String.

str = 'Ankita'
n = 2

new_str = str[:n] + str[n+1:]
print(new_str)