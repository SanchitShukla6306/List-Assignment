#  Write a Python program to print a specified list after removing the 0th, 4th and 5th elements

list= ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow','sam','sad']
index =[0,3,3]

for i in index:
    list.pop(i)
print(list)

    
#second method
list= ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow','sam','sad']
index =list[1:4]
i=list[6:]

final=index+i
print(final)
