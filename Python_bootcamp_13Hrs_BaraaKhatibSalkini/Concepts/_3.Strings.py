#type() - check the data type of a variable
#str() - convert a variable to string 
#len() - check the length of a string
#count() - count the number of occurences of a substring in a string
#replace() - replace a substring with another substring in a string
# + - join two strings together
# f-strings - format strings with variables

name = "Amit"
print(type(name))  #<class 'str'>

age = 31
print(type(age))  #<class 'int'>
print(type(str(age)))   #<class 'str'>

password = "123456"
print(len(password))    #6

text = """
Python is easy to learn.
Python is powerful programming language.
Many people love Python.
"""
print(text.count("Python"))   #3

date = "2024-06-20"
print(date.replace("-", "/"))  #2024/06/20

#Python challange : Convert messy phone number to a clean format with only digits
phone_number = "+1 (123) 456-7890"
new_phone_number = phone_number.replace("+","").replace("(","").replace(")","").replace("-","").replace(" ","")
print(new_phone_number)  #11234567890

folder = "C:/Users/Amit/Documents/"
file = "report.txt"
full_file_path = folder + file
print(full_file_path)   #C:/Users/Amit/Documents/report.txt

name= "Amit"
age = 31    
is_student = True
print("My name is " + name + " and I am " + str(age) + " years old. Am I a student? " + str(is_student))
print(f"My name is {name} and I am {age} years old. Am I a student? {is_student}")      #cleaner, shorter and easier to read

