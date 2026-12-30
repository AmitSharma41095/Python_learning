print(True)
print(False)
print(type(True))   #<class 'bool'>
print(type(False))  #<class 'bool'>

#bool(value) - return True or False based on the value
print(bool(123))  #True
print(bool("Hi"))  #True
print(bool(""))  #False
print(bool(0))  #False
print(bool(None))  #False

#any and all functions
email = ""
phone = "1234567890"
username = ""
#allow registration if any of the fields are filled
print(any([email, phone, username]))   #True - any() returns True if any of the values in the iterable are True
#allow registration if all of the fields are filled
print(all([email, phone, username]))   #False - all() returns True if all of the values in the iterable are True

#isInstance(value,type) - check if a variable is an instance of a specific data type
print(isinstance(5, int))  #True
print(isinstance("Hello", str))  #True
print(isinstance(True, bool))  #True

"Hello".endswith("o")   #True - check if a string ends with a specific substring
"hello".startswith("h")   #True - check if a string starts with a specific substring

#Comparison operators
print(5 == 5)  #True
print(5 != 5)  #False
print(5 > 3)   #True
print(5 < 3)   #False
print(5 >= 5)  #True
print(5 <= 5)  #True

#Logical operators - AND OR NOT
x = 5
print(x > 3 and x < 10)  #True - and operator returns True if both conditions are True
print(x > 3 or x < 10)   #True - or operator returns True if at least one condition is True
print(not(x > 3 and x < 10))  #False - not operator returns the opposite of the boolean value

#Use case 1: Triggers alert when CPU usage is high and memory usage is high
cpu_usage = 85 
memory_usage = 90
if cpu_usage > 80 and memory_usage > 80:
    print("Alert: High CPU and memory usage detected!")

#Use case 2: Allow access if user is admin or has a valid token
is_admin = False
has_valid_token = True
if is_admin or has_valid_token:
    print("Access granted.")

#Membership operators - in and not in
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)  #True - checks if "banana" is in the list fruits
print("grape" not in fruits)  #True - checks if "grape" is not in the list fruits

#identity operators - is and is not
x = [1, 2, 3]
y = [1, 2, 3]
print(x is y)  #False - checks if x and y are the same object in memory
print(x==y)  #True - checks if x and y have the same value

a=10
b=10
print(a is b)  #True - checks if a and b are the same object in memory (small integers are cached in Python)
