#Metodos String são usados para dar uma formatação no texto, semelhante a area de ferramentas do Microsoft Word

#Exemplo

__book__ = input("What's the title of the book?")
print(__book__.lower())#letras minusculas
print(__book__.upper()) #LETRAS MAIUSCULAS
print(__book__.capitalize()) #Primeira letra do paragrafo maiuscula
print(__book__.title()) # Formato Para Titulo

#alguns métodos de string úteis disponíveis em Python são:

"""
words = "the GLORY of GOD is intelligence"

the GLORY of GOD is intelligence


words.capitalize()

The glory of god is intelligence



words.title()

The Glory Of God Is Intelligence



words.upper()

THE GLORY OF GOD IS INTELLIGENCE



words.lower()

the glory of god is intelligence



words.count("g")

1

words.lower().count("g")

3                            """

""""Observe que words.count("g")resultou em 1, porque não contou os dois casos de "G" maiúsculo na frase. Por outro lado, words.lower().count("g")resultou em 3,
 porque primeiro converteu tudo para minúsculas e depois as contou, então quando contou os g's, os G's maiúsculos naquela frase foram primeiro convertidos 
 para g's minúsculos e depois foram contados."""
