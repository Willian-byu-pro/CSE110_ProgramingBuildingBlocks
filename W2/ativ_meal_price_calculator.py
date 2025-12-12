#I added a small question where if the answer is yes, it returns an updated value subtracting the decimal places, 
#but if the 'change' number has no decimals, the question does not appear!

ch = float(input("What is the price of a child's meal? "))
ad = float(input("What is the price of an adult's meal? "))
qntch = int(input("How many children are there? ")) 
qntad = int(input("How many adults are there? "))
print()
subtotal = float((ch*qntch)+(ad*qntad))
print(f"Subtotal: ${subtotal:.2f}")
print()
salestx = float(input("What is the sales tax rate? "))
tax = float((subtotal*salestx/100))
print(f"Sales Tax: ${tax:.2f}")
total = (subtotal + tax)
print(f"Total: ${total:.2f}")
print()
amount = float(input("What is the payment amount? "))
print(f'Change: ${amount-total:.2f}')
print()
change = (amount-total)
decimal_ch = (change%1)

if decimal_ch > 0:
    donate = input(f"Your change is {decimal_ch:.2f} in cents. Would you like to donate this amount? (yes/no): ").strip().lower()
    if donate == "yes":
        print("Thanks to donate!")
        print()
        if donate =="yes":
            newchange = change - decimal_ch
        print(f'New Change: ${newchange}')

    


