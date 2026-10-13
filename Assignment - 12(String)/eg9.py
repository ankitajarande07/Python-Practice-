#9. Python Program to Calculate the Number of Words and the Number of characters present in a string.

str = 'python'

# count charactera
char_count = len(str)

# count words
word_count = len(str.split())

print('number of character', char_count)
print('number of words', word_count)