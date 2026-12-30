#For loop

#List
items = ["Amit", "prachi", 3 , 4, 'A']
for item in items:
    print(f"Item: {item}")   #print each item in the list

print("-----------------------------------------------------------------------------------------")
#Tuple
items = ("Amit", "prachi", 3 , 4, 'A')
for item in items:
    print(f"Item: {item}")   #print each item in the tuple

print("-----------------------------------------------------------------------------------------")
#String
items = "Hello Amit!"
for item in items:
    print(f"Item: {item}")   #print each item in the string

print("-----------------------------------------------------------------------------------------")
#Range(start,stop,step)
for i in range(5):   #0,1,2,3,4
    print(f"Item: {i}")   #print numbers from 0 to 4

print("-----------------------------------------------------------------------------------------")
for i in range(1,10,2):   #1,3,5,7,9
    print(f"Item: {i}")   #print numbers from 1 to 9 with a step of 2
print("-----------------------------------------------------------------------------------------")

#Use cases 
#1. Total of a list of numbers
numbers = [1, 2, 3, 4, 5]
total = 0
for number in numbers:
    total += number
print(f"Total: {total}")   #print the total of the numbers in the list

print("-----------------------------------------------------------------------------------------")
#2. Cleanup and transform a list of strings
strings = ["  hello  ", "  world  ", "  python  "]  
for i in strings:
    new_item = i.strip().upper()
    print(f"Transformed Item: {new_item}")

print("-----------------------------------------------------------------------------------------")
print("Multiplication Table")
for i in range(1,11):
    print(i,"*",7,"=",i*7)   #print multiplication table of 7

print("-----------------------------------------------------------------------------------------")
print("Multiplication Table")

for i in range(1,6):
    for j in range(1,i):
        print("*")

print("-----------------------------------------------------------------------------------------")
print("Break Statement")
for i in range(1,11):
    if i==5:
        break
    print(i)   #1 2 3 4

print("-----------------------------------------------------------------------------------------")
print("Continue Statement")
for i in range(1,11):
    if i==5:
        continue
    print(i)   #1 2 3 4 6 7 8 9 10

print("-----------------------------------------------------------------------------------------")
#for else

items = [1,3,5,7]
for item in items:
    if item%2==0:
        print("Even number found :", item)
        break
else:
    print("All numbers are odd")

print("-----------------------------------------------------------------------------------------")

#nested loops
for i in range(3):
    for j in range(2):
        print(f"({i},{j})")

print("-----------------------------------------------------------------------------------------")
colors = ['red', 'blue', 'green']
sizes = ['L','M','S']

for color in colors:
    for size in sizes:
        print(f" {color} Size = {size}")