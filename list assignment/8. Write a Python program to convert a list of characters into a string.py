#Write a Python program to convert a list of characters into a string.

list = ['H', 'e', 'l', 'l', 'o']

result = ''.join(list)
print(result)


#2nd method'
result=""
for char in list:
    result += char

print(result)
        

    
