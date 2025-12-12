#I added an "if" on line 21 to avoid errors when entering the menu data.




#shopping Cart

cart_items = []  # Lista para armazenar os nomes dos itens
cart_prices = []  # Lista para armazenar os preços dos itens

while True:
    print("\nWelcome to the Shopping Cart Program!")
    print("Please select one of the following: ")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")
    choice = str(input("Please enter an action: "))

    if choice not in ["1", "2", "3", "4", "5"]:
           print()
           print("Invalid choice. Please enter a number between 1 and 5.")
           print()
    

    if choice == "1":
       item_name = input("What item would you like to add? ")
       item_price = float(input(f"What is the price of '{item_name}'? "))
       cart_items.append(item_name)  # Adiciona o nome do item à lista
       cart_prices.append(item_price)  # Adiciona o preço à lista
       print(f"'{item_name}' has been added to the cart.")

    if choice == "2":
      print("\nThe contents of the shopping cart are:")
      for i in range(len(cart_items)):
          print(f"{i + 1}. {cart_items[i]} - ${cart_prices[i]:.2f}")
           #{i + 1}Ajuste para corresponder à lista (base 0)
           #As referencias das listas Ex.: {cart_itens[i]} serve para que apareça o produto que acordo com o reultado do Indice {i}

    if choice == "3":
     print("\nThe contents of the shopping cart are:")
     for i in range(len(cart_items)):
        print(f"{i + 1}. {cart_items[i]} - ${cart_prices[i]:.2f}")
        #{i + 1}Ajuste para corresponder à lista (base 0)
        #As referencias das listas Ex.: {cart_itens[i]} serve para que apareça o produto que de acordo com o reultado do Indice {i}
        #Repetimos a variavel para que a lista seja exibida.
     index = int(input("Which item would you like to remove? ")) - 1

     if 0 <= index < len(cart_items): #Se o indice for maior que Zero e menor que a contagem "i" entre os itens da Lista 
        removed_item = cart_items.pop(index) #o indice sera usado como numero "pop" = "remover" entre os itens da lista
        cart_prices.pop(index)#o indice sera usado como numero "pop"
        print(f"'{removed_item}' has been removed from the cart.")
     else:
        print("Sorry, that is not a valid item number.")

    if choice == "4":

       total = sum(cart_prices)
       print(f"\nThe total price of the items in the shopping cart is ${total:.2f}")
       

    if choice == "5":
       print("Thank you. Goodbye.")
       break

    
        




