# Anagram string : two string the same characters with the same frequency, but their order can be different.

#str1 = 'listen'
#str2 = 'silent'

#str1 = 'earth'
#str2 = 'heart'

str1 = 'hello'
str2 = 'world'

if sorted(str1) == sorted(str2):
    print('Anagram string')
else:
    print('not anagram string')

