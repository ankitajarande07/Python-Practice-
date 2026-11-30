# WAP to reverse the list in a same list....

li = [10,20,30,40,50]

li.reverse()
print("Reverse list:", li)

         # OR

li = [10, 20, 30, 40, 50]
left = 0
right = len(li)-1
while left < right:
    li[left], li[right] = li[right], li[left]
    left += 1
    right -= 1

print(li)   




#Q. Find the second largest element from list...
li = [10,20,30,11,9]

largest = li[0]
second_largest = li[0]

for i in li:
   if i > largest:
     second_largest = largest
     largest=i
   elif i > second_largest and largest: 
       second_largest = i
print('Second_largest', second_largest)       
     


#Q. Count the  frequency of each element in a list...
li = [10,20,30,10,10,35,30]

frequency = {}

for i in li:
   if i in frequency:
      frequency[i] += 1
   else:
      frequency[i] = 1

print("frequency", frequency)      
      

#Q. You have to duplicate element from list without using set 
li = [10,20,22,20,25,40,15,25,50]

li2 = []

for i in li:
   if i not in li2:
      li2.append(i)

print('Duplicate Elemunt:', li2)      