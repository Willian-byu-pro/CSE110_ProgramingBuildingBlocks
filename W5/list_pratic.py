friends = []
amigo = ""

while amigo != "end":
    amigo = input("Type the name of a friend: ")
    friends.append(amigo)

print("The friends are:")
for friend in friends:
 if friend != "end":
    print(F"{friend}")
     

