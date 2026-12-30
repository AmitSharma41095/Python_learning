Str = "Hello"
print(Str.upper())
print(type(Str))

a=10
# print(a.upper()) #AttributeError: 'int' object has no attribute 'upper

print(2 + 3)    #5
print("2"+"3")  #23

a = 20
print(a, "is of type", type(a))
b= 20.5
print(b, "is of type", type(b))
c = "Hello"
print(c, "is of type", type(c))
d = True
print(d, "is of type", type(d))
e = None
print(e, "is of type", type(e))
f = ""
print(f, "is of type", type(f))


text = "hi"
number = 10
print(text, "is of type", type(text))
print(number, "is of type", type(number))
print(len(text))
print(text.upper())

#Python Challange
#Create 5 varaibles - age, height, name, Are you a student?, Something with no value
#print values, datatypes and length of all variables

age = 31
height = 5.6
name = "Amit"
is_student = True
no_value = None

print(age, "is of type", type(age))
print(height, "is of type", type(height))
print(name, "is of type", type(name), "and length is", len(name))
print(is_student, "is of type", type(is_student))
print(no_value, "is of type", type(no_value))
