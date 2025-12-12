pnum = int(input("Please type a positive number: "))

while pnum < 0:
 print("Sorry, that is a negative number. Please try again.")

 pnum = int(input("Please type a positive number: "))

print(f"The number is: {pnum}")

candy = str(input("May I have a piece of candy? ")).lower()

while candy != "yes":
 candy = str(input("May I have a piece of candy? ")).lower()

print("Thank you.")