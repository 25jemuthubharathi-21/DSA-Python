# Day 6 - Strings Basics
# Topic: Basic String Operations

"""
1. What is a string in Python?
2. How do you access the first and last characters?
3. What is string slicing?
4. How do you convert a string into uppercase?
5. How do you convert a string into lowercase?
6. How do you replace a word in a string?
7. How do you find the length of a string?
8. How do you iterate through a string using a for loop?
"""

# Create a string
s = "hello world"

# Print the first character
print(s[0])

# Print the last character
print(s[-1])

# Extract the first five characters
print(s[0:5])

# Convert the string into uppercase
print(s.upper())

# Convert the string into lowercase
print(s.lower())

# Replace world with python
print(s.replace("world", "python"))

# Find the length of the string
print(len(s))

# Print each character one by one
for ch in s:
    print(ch, end=" ")

# Move to the next line
print()
------------------------------------------------------------
1. reverse a string
s="Hello" 
reverse= s[::-1] #reversing the string using string slicing
print(reverse) #olleH
------------------------------------------------------------
Palnindrome
------------------------------------------------------------
2. check palindrome
s="madam"
reverse=s[::-1] #reversing the sting s
if s==reverse: #comparing the original and reversed string
  print("palindrome")
else:
  print("not palindrome") 
-------------------------------------------------------------
output:
palindrome
-------------------------------------------------------------
3. count character occurance
s= input("Enter a string:")
ch= input("Enter a character:") #get search to the character
count=0 #initialize counter
for i in s: #check each character
  if i==ch:
    count= count+1
print("Character occurs",count,"times")
--------------------------------------------------------------
output:
Enter a string: Banana
Enter a character: a
Character occurs 3 times
--------------------------------------------------------------
