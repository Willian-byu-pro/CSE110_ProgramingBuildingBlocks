#I added a small evaluation code with a return message that was also part of my studies,where it asks for a rating regarding the activity and, based on the response, returns a message.

print("Please enter the following:")
print()
adjective = input("adjective: ")
animal =input("animal: ")
Verb = input("verb: ")
exclamation =input("exclamtion: ")
verb1 = input("verb: ")
verb2 = input("verb: ")
print()
print("Your story is:")
print()
print(f""" The other day, I was really in trouble. It all started when I saw a very
{adjective.lower()} {animal.lower()} {Verb.lower()} down the hallway. "{exclamation.capitalize()}!" I yelled. But all
I could think to do was to {verb1} over and over. Miraculously,
that caused it to stop, but not before it tried to {verb2.lower()} 
right in front of my family.""")
print()
avaliation = input("Please rate this Clever Stories from 1 to 5: ")
print()

if avaliation.isdigit():
    avaliation = int(avaliation)

if 1 <= avaliation <= 5:
    
    if avaliation <= 3:
        print("I appreciate your feedback! I will keep studying to improve!")

    elif avaliation >= 4:
        print("Thank you for your excellent evaluation!")