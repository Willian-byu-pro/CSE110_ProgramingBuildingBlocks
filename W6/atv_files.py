peoples = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

# Loop para percorrer cada elemento da lista 'peoples'
for people in peoples:
    # O método split(" ") separa o nome e a idade, criando uma lista com dois elementos
    # O problema aqui é que a lista resultante está sendo colocada dentro de outra lista
    people_up = [people.split(" ")]

    # Exibe a estrutura criada (lista dentro de lista)
    print(people_up)

# Inicializa a variável 'max_old' com um valor baixo para garantir que qualquer idade será maior
max_old = -1

# Percorre a lista 'people_up' para encontrar a maior idade
for item in people_up:
    old = item[1]  # Aqui ocorre um erro porque 'item' é uma lista aninhada e 'item[1]' não contém a idade

    # A comparação falha porque 'old' ainda está como string e 'max_old' é um inteiro
    if old > max_old:
        # Atualiza 'max_old' caso a idade atual seja maior que a armazenada
        max_old = old

# Exibe a maior idade encontrada
print(f"The maximum old is: {max_old}")

