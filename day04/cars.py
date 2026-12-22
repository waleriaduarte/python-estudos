# metodo sort()

cars = [ 'bmw', 'audi', 'toyota', 'subaru']
cars.sort() # o metodo sort() altera permanentemente a ordem da lista
print(cars) # a lista agora está em ordem alfabetica -> ['audi', 'bmw', 'subaru', 'toyota']

# podemos também ordenar nossa lista em ordem alfabética reversa

cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort(reverse=True)
print(cars)

# ordenando uma lista temporariamente com a função sorted()

cars = ['bmw', 'audi', 'toyota', 'subaru']
print("here is the original list:")
print(cars)

print("\nhere is the sorted list:")
print(sorted(cars))

print("\nhere is the original list again:")
print(cars)

#exbindo uma lista em ordem inversa com o metodo reverse()

cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()
print(cars)

# identificando o tamanho de uma lista com a função len()

cars = ['bmw', 'audi', 'toyota', 'subaru']
len(cars)

