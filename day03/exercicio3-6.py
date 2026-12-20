# 3.6 você acabou de encontrar uma mesa maior de jantar, agora há mais espaço disponível.
# convide mais três pessoas para o jantar

# - comece com o programa o exercicio 3.4 ou 3.5. no final do programa, adicione um print()
# informando às pessoas que encontrou uma mesa maior.

# - use um insert() para adicionar um convidado novo ao inicio de sua lista
# - use um insert() para adicionar um convidado novo no meio da lista
# - use um append() para adicionar um convidado novo no final da sua lista

# - exiba um conjunto novo de mensagens de convite, um para cada pessoa em sua lista

convidados = ['Elise', 'Anya', 'Katie']
message = f"{convidados[0].title()} gostaria de jantar comigo hoje?"
message_2 = f"{convidados[1].title()} gostaria de jantar comigo amanhã?"
message_3 = f"{convidados[2].title()} gostaria de jantar comigo essa semana?"

print(message)
print(message_2)
print(message_3)
print("pessoal, consegui uma mesa maior, vamos jantar juntas!")

convidados.insert(0, 'Grace')
convidados.insert(2, 'Lisbeth')
convidados.append('Claire')

message_4 = f"{convidados[0].title()} vamos jantar todas juntas?"
message_5 = f"{convidados[1].title()} vamos jantar todas juntas?"
message_6 = f"{convidados[2].title()} vamos jantar todas juntas?"
message_7 = f"{convidados[3].title()} vamos jantar todas juntas?"
message_8 = f"{convidados[4].title()} vamos jantar todas juntas?"
message_9 = f"{convidados[5].title()} vamos jantar todas juntas?"

print(message_4)
print(message_5)
print(message_6)
print(message_7)
print(message_8)
print(message_9)