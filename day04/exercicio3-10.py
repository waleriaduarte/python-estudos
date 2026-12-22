# 3.10 Funções: Pense em coisas que você conseguiria armazenar em uma lista.
# Por exemplo, você pode criar uma lista de montanhas, rios, países, cidades,
# idiomas, ou qualquer outra coisa que quiser. Crie um programa com uma lista
# contendo esses itens e, em seguida, use cada função apresentada neste capítulo,
# pelo menos, uma vez.

lista = ['the body', 'carros', 'bicicleta', 'netflix', 'sono'] #ai eu to cansada a lista vai ser aleatoria to afim de mentir nao
print(lista)

# metodo sort()
lista.sort()
print(lista)

# em ordem alfabética reversa
lista = ['the body', 'carros', 'bicicleta', 'netflix', 'sono'] 
lista.sort(reverse=True)
print(lista)

# ordenando uma lista temporariamente com a função sorted()

lista = ['the body', 'carros', 'bicicleta', 'netflix', 'sono'] 
print("here is the original list:")
print(lista)

print("\nhere is the sorted list:")
print(sorted(lista))

print("\nhere is the original list again:")
print(lista)

#exbindo uma lista em ordem inversa com o metodo reverse()

lista = ['the body', 'carros', 'bicicleta', 'netflix', 'sono'] 
print(lista)

lista.reverse()
print(lista)

# identificando o tamanho de uma lista com a função len()


lista = ['the body', 'carros', 'bicicleta', 'netflix', 'sono'] 
len(lista)
print(len(lista))