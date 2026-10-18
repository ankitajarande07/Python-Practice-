#8. Python Program to Count the Frequency of Words Appearing in a String Using a dictionary.

string = input('Enter the string:')

words = string.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1         # barbar word mila
    else:
        frequency[word] = 1           # Pehli bar woed mila

print("Word frequency:", frequency)