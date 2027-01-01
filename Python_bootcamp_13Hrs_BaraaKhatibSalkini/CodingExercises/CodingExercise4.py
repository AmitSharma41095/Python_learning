print("-----------------------------------------------------------------------------------------")
print("                                       Data Types")
print("-----------------------------------------------------------------------------------------")

# Print a label with upper()

# The city library mails books to readers who cannot come in, and the post office reads 
# labels best in capital letters. The librarian wants a script that prints the label from 
# a reader's address.

# What you get in the starter code:
# name: the name of the reader
# street: the street
# house_number: the house number, a whole number
# postal_code: the postal code, as text, so a leading zero stays
# city: the city

# Your task:
# Create city_line: the postal code, one space, and the city in capital letters, like 10115 BERLIN.
# Print the three lines of the label exactly like the example. Every letter is a capital letter.
# The tests also try other values, so build every result from the given variables.

# The tests also try other addresses here, so keep these five lines.
name = "Maria Scott"
street = "Main Street"
house_number = 12
postal_code = "10115"
city = "Berlin"

# Your code below: city_line, then print the three lines of the label.
city_line = postal_code.upper() + " "+ city.upper()
name = name.upper()
street = street.upper()
print(f"{name}\n{street} {house_number} \n{city_line}")

#Output:
# MARIA SCOTT
# MAIN STREET 12 
# 10115 BERLIN