# Write a Python program to count the number of strings where the string length is 2 or more and the first and last characters are same from a given list of strings.

words=['abc', 'xyz', 'aba', '1221','a']
count = 0
for word in words:
    if len(word) >= 2 and word[0] == word[-1]:
        count += 1
print(count)

