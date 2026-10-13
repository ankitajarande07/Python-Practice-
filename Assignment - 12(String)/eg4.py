#4. Python Program to Form a New String where the First Character and
#   the Last Character have been Exchanged

str = 'Python'

if len(str) >= 2:
    new_str = str[-1] + str[1:-1] + str[0]

print(new_str)    