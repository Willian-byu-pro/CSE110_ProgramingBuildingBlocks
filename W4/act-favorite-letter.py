favorite_letter = input("Whats your favorite letter?").lower()

tema = "Commitment"

for letter in tema:
    if letter == favorite_letter:
        print("_", end="")
    else:
        print(letter.lower(), end="")

