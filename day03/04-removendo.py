# removendo elementos da lista - instrução del
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
del motorcycles[0] # removendo o elemento da posição 0 (honda) da lista
print(motorcycles)

# removendo elementos da lista - metodo pop()
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle) # nao entendi esse muito bem nao, vou ver mais sobre ele dps

# removendo um elemento por valor - metodo remove()
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

motorcycles.remove('ducati') # remove o valor 'ducati'
print(motorcycles) # saída = honda, yamaha, suzuki

# removendo o valor 'ducati' e justificando o pq removemos
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)
too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f"\nA {too_expensive.title()} is too expensive for me.")

# o metodo remove() deleta somente a primeira ocorrencia do valor especificado.
# se existir a possibilidade de o valor aparecer mais de uma vez na lista, é necessário
# usar um loop afim de garantir que todas as ocorrências do valor sejam removidas