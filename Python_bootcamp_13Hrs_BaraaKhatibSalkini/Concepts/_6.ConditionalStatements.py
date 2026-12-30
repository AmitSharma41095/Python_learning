# if elif else
# Nested if

marks = 65

if marks >=90:
    print("Grade: A")
elif marks>=80:
    print("Grade: B")
elif marks>=70:
    print("Grade: C")
else:
    print("Grade: D")

print("="*100)
#Ternary operator - conditional expression
age = 5
status = "Adult" if age >= 18 else "Not Adult"
print(status)

#2 inline if statements
age = 20
status = "Adult" if age >= 18 else "Not Adult" if age >= 13 else "Child"
print(status)

#Match case statement - Python 3.10+
country = "Indiar"

match country:
    case "United States":
        print("US")
    case "India":
        print("IN")
    case _:
        print("Unknown Country")