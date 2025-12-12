#I added a limit of only 6 attempts in my game. After the 6 guesses, the game ends with the revelation of the secret word.

print("Welcome to the word guessing game!")
print()


secret ="jesus"
num_guesses = 0
max_guesses = 6


print("Your hint is:", end="")     
for letter in secret:
    if letter:                   # faz com que toda vez que letter ser ativo dara um print com um anderline "_" como secret tem 5 letras o loop vai repetir anderline para cada uma delas 
        print("_ ", end="")
#______________________________________ // ______________________________________________________________________
print()
        
while  5 >= num_guesses: #Entra em um loop infinito para sair apenas quando acertar a palavra secreta
 
 print()

 guess = input('What is your guess? ').lower().strip() #Lower é para deixar a resposta padrão em minusculo e strip padrão sem espaços ou caracteres

 while len(guess) != len(secret):  # Esse cria um loop de erro caso a quandtidade entre as letras sejam diferentes (usamos o "len()"" quando queremos comparar quantidades)
    print("Sorry, the guess must have the same number of letters as the secret word.")

    guess = input('What is your guess? ').lower().strip()
       
    
#____________________________________________//___________________________________________________________________________

 for i in range(len(secret)):
    if guess[i] == secret [i]:  #O i dentro dos colchetes ([]) serve para acessar cada letra do palpite e compará-la com a palavra secreta.
         
                               #Ele permite que o código percorra a palavra posição por posição, sem precisar escrever manualmente guess[0], guess[1], etc.

                                # Sem o i, o código não conseguiria comparar as letras corretamente e dar as dicas.
         print(guess[i].upper(), end='')

    elif guess[i] in secret: # Isso indica, se na palavra secrta tiver alguma letra ou em outras palavras "i" referente ao chute, ela terá o resultado a seguir:
       print(guess[i].lower(), end='')
       
    else:
       print("_", end="")
       
 print()
 num_guesses +=1  #Ao final do loop a variavel guess vai sendo contabilizada, quantas vezes fizer o loop sera contabilizado.      

#________________________________________________________________//______________________________________________

 if guess.lower() == secret:
  print("Congratulation")
  print(f"Number guesses:{num_guesses}")

 if num_guesses >= max_guesses and guess != secret:
    print(f" You lost. The secret word was: {secret}.")