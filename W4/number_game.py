import random

secret_number_yease = random.randint(1,5)
secret_number_normal = random.randint(1,10)
secret_number_hard = random.randint(1,500)
#-----------------------//-------------------------------------------

level = str(input("Select your level: Yease - Normal - Hard ")).lower()
if level =="yease":
   magic_number = secret_number_yease

if level =="normal":
   magic_number = secret_number_normal

if level =="hard":
   magic_number = secret_number_hard

 



attenpt = 0


guess = int(input("What is your guess? "))

while guess != magic_number:
 if guess > magic_number:
    print("Lower")
    guess = int(input("What is your guess? "))
    attenpt +=1

 if guess < magic_number:
    print("Higher")
    guess = int(input("What is your guess? "))
    attenpt +=1


else:
   print("You guessed it!")
   print(f"Your guesses:{attenpt}")

Play_again = str(("Are you to play again? Yes or No")).lower()
while Play_again =="Yes":