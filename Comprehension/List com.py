# WAP to add 10 number in list.
#li = []
#for i in range (1,11):
#   li.append(i)
#print(li)

#COM:
#li =[i for i in range(1,11)]
#print(li)

# WAP to square find 
#li = []
#for i in range(1,11):
#   li.append(i**2)
#print(li)  

#Comprehension:
#sqr = [i**2 for i in li]
#print(sqr)

# WAP to upper case
#str = 'firstbit'
#res = [i.upper() for i in str]
#print(res)

#COM:
#str = 'firstbit'
#res = [i.upper() for i in str]
#print(res)


# WAP to revers the list
#li = ['I', 'am', 'good', 'in', 'python']
#li.reverse()
#print(li)

#COM:
#li = ['I', 'am', 'good', 'in', 'python']
#res = [i for i in li]
#print(res)


#WAP to 1 to 100 even and odd number
#li = []
#for i in range(1,101):
#    if i%2!=0:
#     li.append(i)
#print(li)     

#com:
#li = [i for i in range(1,101) if i%2!=0]
#print(li)

#WAP to even and odd no
#li = []
#for i in range(1,11):
#   if i%2==0:
#      print('Even')
#   else:
#      print('odd') 

#COM:
#li = ['Even' if i%2==0 else 'odd' for i in range(1,11)]
#print(li)    

#li = []
#for i in range(10000000):
#   li.append(i)
#print(li)   


#dic = {}
#for i in range(1,10):
#    dic[i]=i**i
#print(dic)    


#COM:
dic={i:i*i for i in range(1,10)}
print(dic)