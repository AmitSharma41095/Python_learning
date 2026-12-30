import math

#Built in functions
print(len("Python"))    #6

#Standard library - Import and use
print(math.ceil(24.6))  #25

#User defined functions
def greet():
    print("Hello !!")
greet()                 #Hello !!

print("-----------------------------------------------------------------------------------------")
#Parmerters and Arguments
def clean_name(name):   #parameter in function definition
    print(name.strip().lower())

clean_name("    Amit  ")    #argument in function call
clean_name("Prachi  ")

print("-----------------------------------------------------------------------------------------")
#Variable scope - Global, local, Parametrized

last_name = "Sharma"        #global variable
def clean_name(name):       #parameter
    cleaned = name.strip().lower()  #local variable
    print("Raw data :",name)
    print("Cleaned data :", cleaned)
    print("Combined name : ", cleaned + last_name)

clean_name("    Amit  ")    #argument in function call
clean_name("Prachi  ")

print("-----------------------------------------------------------------------------------------")
#positional and keyword arguments
#default parameter

def person(first_name, last_name, country, continent="Europe"):         #default parameter continent, if value in argument use that else use default value
    full_name = first_name.strip().lower() +" "+ last_name.strip().lower()
    print(full_name, " from ", country, " & Continent ",continent)

person("Amit", "Sharma", "India", "Asia")                                   #positional arguments
person(country="USA", last_name="Thapliyal", first_name="Prachi")           #keyword arguments - here default parameter used for continent
person("Kamal", last_name="Khan", country="pakistan", continent="Africa")   #mixed arguments

print("-----------------------------------------------------------------------------------------")
# *args - accept multiple arguments of same type and store it in a tuple

def total_numbers(*args):       #<class 'tuple'>
    print(type(args))       
    print(sum(args))

total_numbers(1,2,3,4,5)
total_numbers(1,2)

print("-----------------------------------------------------------------------------------------")
# **kwargs - accepts value of different types and only keyword arguments can be passed

def users(**kwargs):
    print(type(kwargs))     #<class 'dict'>
    print(kwargs)

users(first="Amit", last="Sharma", age=31, gender='M')                  #{'first': 'Amit', 'last': 'Sharma', 'age': 31, 'gender': 'M'}
users(first_name="Amit", last_name="Sharma", age_new=31, gender='M')    #{'first_name': 'Amit', 'last_name': 'Sharma', 'age_new': 31, 'gender': 'M'}

print("-----------------------------------------------------------------------------------------")

#returns value
def full_name(first,last):
    full = first.lower() + " " + last.lower()
    return full.lower(), full.upper()

name1 = full_name("Amit", "Sharma")
print(name1)

print("-----------------------------------------------------------------------------------------")
#Action function : Store application logs in a file

def write_log(message):
    with open("app.log","a") as file:
        file.write(message + "\n")

# write_log("Application started")

print("-----------------------------------------------------------------------------------------")
# Transformation function : Clean an email and split it into username and domain

def clean_and_split_email(email):
    cl_email = email.strip().lower()
    username, domain = cl_email.split("@")
    return {"username": username, "domain":domain}

print(clean_and_split_email("amitsharma@gmail.com"))

print("-----------------------------------------------------------------------------------------")
#Validation function : Validates a condition and returns a boolean result
#Check if a password meets the minimum length of 8 characters

def is_valid_password(password):
    return len(password) >=8

print(is_valid_password("1234567"))     #False
print(is_valid_password("12345678"))    #True

#Check whether an email has a basic valid format
def is_valid_email(email):
    return "@" in email and "." in email

print(is_valid_email("Amit@gmail.com")) #True
print(is_valid_email("Amitgmail.com"))  #False
print(is_valid_email("Amit@gmailcom"))  #False

print("-----------------------------------------------------------------------------------------")
#Orchestrator function : Controls program flow by calling other functions in correct order

# Receive an email from user
# Validate the is_valid_email
# If it is invalid, Log an error in a file
# If it is valid, clean and structure the email
# Log each step of the program 
