#Atividade function




def display_regular(the_message): #Recebe uma string e a imprime exatamente como foi recebida.
  print(the_message)


def display_uppercase(the_message):  #Recebe uma string, converte-a para maiúsculas e depois a imprime.
  maiuscula = the_message.upper() 
  print(maiuscula)



def display_lowercase(the_message): #Recebe uma string, converte-a para letras minúsculas e depois a imprime.
  minuscula = the_message.lower()

  print(minuscula)




the_message1 = input("What is your message? ")

display_regular(the_message1)
display_uppercase(the_message1)
display_lowercase(the_message1)