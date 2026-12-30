x=5
y=10.5
z=2+4j

print(x, "is of type", type(x))
print(y, "is of type", type(y))
print(z, "is of type", type(z))

#convert string to int
a="10"
print(a, "is of type", type(a))
print(int(a), "is of type", type(int(a)))

#convert float to int
b=10.5
print(b, "is of type", type(b))
print(int(b), "is of type", type(int(b)))

#convert int to float
c=10   
print(c, "is of type", type(c))
print(float(c), "is of type", type(float(c)))

#number operators
print(2 + 3)    #5
print(2 - 3)    #-1
print(2 * 3)    #6
print(2 / 3)    #0.6666666666666666
print(5 // 2)   #2  #floor division - divides 2 numbers and rounds down.
print(6 % 4)    #2
print(2 ** 3)   #8  #exponent - 2 raised to the power of 3

x=2
x += 3   #x = x + 3
print(x)    #5

#absolute value - abs()
print(abs(-5))  #5

#round() - rounds a number to the nearest integer
price = 35.4523
print(round(5.6))   #6
print(round(5.4))   #5
print(round(price, 2))   #35.45 - round to 2 decimal places

#floor() - rounds a number down to the nearest integer
#ceil() - rounds a number up to the nearest integer
import math
print(math.floor(5.6))  #5
print(math.ceil(5.4))   #6

# truncate() - removes the decimal part of a number and returns the integer part
print(math.trunc(5.6))  #5

#random()
import random
print(random.random())  #0.37444887175646646 - generates a random float number between 0 and 1
print(random.randint(1, 10))   #7 - generates a random integer between 1 and 10

#validating number
x=7.0
print(x.is_integer())   #True - checks if the number is an integer
print(isinstance(x, int))   #False - checks if the number is an instance of int

y=7.5
print(y.is_integer())   #False - checks if the number is an integer
print(isinstance(y, float))   #True - checks if the number is an instance of float

#Python Challenge : Generate a random number between 1 and 100 and check if it is even or odd

