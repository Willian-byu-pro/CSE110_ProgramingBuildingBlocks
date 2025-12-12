#Using Different Dara Types

age = int(input("How old are you?"))

int(print(f"Your next birthday, you will be {age+1}"))
print()
cartoons = int(input('How many egg cartons do you have? '))
print(f'You have {cartoons*12} eggs')
print()
cookies =int(input('How many cookies do you have?')) 
people = int(input('How many people are there?')) # COnvertir Cookies e people em numeros inteiros para que não fosse identificados como String*(textos e caracteres)
result = (cookies/people) 
float(print(f"Each person may have {result} cookies"))