#10. 10.Python Program to Take in Two Strings and Display the Larger String without using built-in function.

str1 = 'Firstbit solution'
str2 = 'Firstbit Education'

count1 = 0
count2 = 0

# count characters of first string
for char in str1:
    count1 = count1 + 1

# count characters of second string
for char in str2:
    count2 = count2 + 1

if count1 > count2:
    print('larger str:', str1)
elif count2 > count1:
    print('larger str:', str2)   
else:
    print('both string are equal length') 


