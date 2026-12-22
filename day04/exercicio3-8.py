# 3.8 Conhecendo o mundo: Pense em pelo menos cinco lugares do mundo que você gostaria de conhecer

# Armazene esses locais em uma lista. Verifique se ela não está em ordem alfabética. 

locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
print(locais)

# Exiba sua lista na ordem original. Não se preocupe em exibir a lista ordenada- mente;
# basta exibi-la como uma lista crua do Python. 

print("\nhere my original list:")
print(locais)

# Use sorted() para exibir sua lista em ordem alfabética, sem alterar a lista original. 

print("\nhere is my sorted list:")
print(sorted(locais))

# Mostre que sua lista ainda está na ordem original exibindo-a. 

print(locais)

# Use o sorted() para exibir sua lista em ordem alfabética reversa, sem alterar a ordem original dela 


locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
print("\nhere is my list:")
print(sorted(locais))
locais.sort(reverse=True)
print("\nhere is my list in reverse:")
print(locais)

# Demonstre que sua lista ainda está na ordem original exibindo-a mais uma vez. 

print("\nhere is my original list:")
print(locais)

# Use o reverse() para alterar a ordem de sua lista. Exiba essa lista para mostrar que sua ordem foi alterada 

locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
print("\nhere is my list again:")
print(locais)

locais.reverse()
print("\nhere is my list in reverse:")
print(locais)

# Use o reverse() para alterar a ordem de sua lista novamente. Exiba-a a fim de mostrar que voltou à ordem original. 

locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
print("\nhere is my list again:")
print(locais)

locais.reverse()
print("\nhere is my list back to original:")
print(locais)

# Use o sort() para alterar sua lista para que ela seja armazenada em ordem alfabética.

locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
locais.sort()

# Exiba a lista para mostrar que sua ordem foi alterada.

print(locais)

# Use sort() para alterar sua lista, de modo que ela seja armazenada em ordem alfabética inversa.

locais = ['japao', 'coreia', 'italia', 'maceio', 'frança']
locais.sort(reverse=True)

# Exiba a lista para mostrar que sua ordem foi alterada.

print(locais)





