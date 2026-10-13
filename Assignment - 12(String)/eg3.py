#3. Python Program to Detect if Two Strings are Anagrams.

#Anagram: The same characters with the same frequency, but their order can be different. 

str1 = 'ankita'
str2 = 'sayli'

#str1 = 'listen'
#str2 = 'silent'

if sorted(str1) == sorted(str2):
    print('The string are anagram.')
else:
    print('The string are not anagram.')    