i=0
while(i<=5):
    print(i)
    i+=1

print("-----------------------------------------------------------------------------------------")

answer = ""
while answer != "yes":
    answer = input("Do you agree? (yes/no): ").lower()
print("Thank you for answering Yes")

print("-----------------------------------------------------------------------------------------")

while True:
    answer = input("Do you agree? (yes/no): ").lower()
    if answer == "yes":
        print("Thank you for answering Yes")
        break