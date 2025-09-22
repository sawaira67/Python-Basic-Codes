l1 = [1,8,7,2,21,15]
#sorting of lists
#• l1.sort(): updates the list to [1,2,7,8,15,21]
l1.sort()
print(l1)

# l1.reverse(): updates the list to [15,21,2,7,8,1]
l1.reverse()
print(l1)

# l1.append(8): adds 8 at the end of the list
l1.append("Mike")
l1.append("75")
print(l1)

# l1.remove(21): Will remove 21 from the list.
l1.remove(21)
print(l1)

# l1.pop(2): Will delete element at index 2 and return its value.
l1.pop(3)
print(l1)

# l1.insert(3,8): This will add 8 at 3 index (list.inser(index,element))
l1.insert(3,8)
print(l1)

#empty list
l2=[]
print(l2)
#index finding method
cars=["BMW","Mercedes","Civic","Ford","Ferrari"]
a=cars.index("Ford")
print(a)
#Extend Method (use to combine lists)
cars=["BMW","Mercedes","Civic","Ford","Ferrari"]
car=["Thar"]
cars.extend(car)
print(cars)
#clear Methos (To remove all elemnts from list)
list3=[10,45,36,96]
list3.clear()
print(list3)
#Count Method
list5=[10,89,36,45,3698]
c=list5.count(10)
print(c)