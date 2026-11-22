
li = [[10,20], [30,40], [50,60]]

#res = [for i in x for x in li]

res = [num for x in li for num in x]
print(res)