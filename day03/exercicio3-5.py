# 3.5 mudando a lista de convidados: você acabou de ficar sabendo  que um dos
# convidados não conseguirá ir ao jantar, assim precisa enviar um conjunto novo
# de convites. é necessário convidar outra pessoa.

# - comece com o programa do exercício 3.4. no final do programa, adicione um print()
# informando o nome do convidado que nao irá ao jantar

# - modifique sua lista substituindo o nome do convidado que não pode comparecer
# pelo nome da pessoa nova que você está convidando

# - exiba um segundo conjunto de mensagens de convite, uma para cada pessoa que ainda
# nao consta em sua lista

convidados = ['Elise', 'Anya', 'Lisbeth']
message = f"{convidados[0].title()} gostaria de jantar comigo hoje?"
message_2 = f"{convidados[1].title()} gostaria de jantar comigo amanhã?"
message_3 = f"{convidados[2].title()} gostaria de jantar comigo essa semana?"
print(message)
print(message_2)
print(message_3)

print("Lisbeth não aceitou seu pedido para jantar, convide outra pessoa")
convidados = ['Elise', 'Anya', 'Katie']
message_4 = f"{convidados[0].title()} gostaria de jantar comigo hoje?"
message_5 = f"{convidados[1].title()} gostaria de jantar comigo amanhã?"
message_6 = f"{convidados[2].title()} gostaria de jantar comigo essa semana?"
print(message_6)
