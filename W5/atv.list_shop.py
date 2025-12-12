#shop list

print("Please enter the items of the shopping list (type: quit to finish):")

shopping_list = []
item = ""


while item != "quit":
    item = input("Item: ")
    if item != "quit":
     shopping_list.append(item)
print()
print("The shopping list is:")

for result in shopping_list:
   print(result)

print()
print("The shopping list with indexes is:")

for i in range(len(shopping_list)):
   item = shopping_list[i]

   print(f"{i} . {item}")


   





