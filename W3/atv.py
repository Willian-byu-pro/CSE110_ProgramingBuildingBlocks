print("Choose two integers.")
print()

num1 = int(input("What is the first number? "))
num2 = int(input("What is the second number? "))

if num1 > num2 :print("The first number is greater")
else : print("The first number is not greater")


if num1 == num2: 
    print("The numbers are equal")
else: print("The numbers are not equal")

if num2 > num1: 
    print("The second number is greater")
else:
    print("The second number is not greater")


print()

animal = input("What is your favorite animal? ")
animal1 = animal.lower()

if animal1 == "horse":
    print('That one is my favorite.')
else:
    print('That one is not my favorite.')