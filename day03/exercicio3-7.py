# 3.7 reduzindo a lista de convidados: você acabou de descobrir que sua mesa
# nova de jantar não chegará a tempo e agora tem espaço somente para doois convidados

# - comece com o programa do exercicio 3.6. adicione uma linha nova que exiba
# uma mensagem que você pode convidar apenas duas pessoas para o jantar.

# - use o pop() para remover convidados de sua lista, um de cada vez, até que
# restem somente dois nomes nela. sempre que remover um nome de sua lista,
# exiba uma mensagem para essa pessoa informando que lamenta por nao poder
# convida-la para o jantar.

# - exiba uma mensagem para cada uma das duas pessoas que ainda estão na sua lista, informando
# que ainda estão convidadas.

# - use o del para remover os dois ultimos nomes de sua lista, para que ela fique
# vazia. exiba sua lista para ter certeza de que você realmente tem uma lista
# vazia no final do seu programa.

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

print("pessoal, que vacilo... só posso convidar duas pessoas...")
removidas = convidados.pop(5)
print(f"desculpa {removidas}, mas minha mesa é pequena posso convidar duas pessoas ):")

removidas = convidados.pop(4)
print(f"desculpa {removidas}, mas minha mesa é pequena posso convidar duas pessoas ):")

removidas = convidados.pop(2)
print(f"desculpa {removidas}, mas minha mesa é pequena posso convidar duas pessoas ):")

removidas = convidados.pop(0)
print(f"desculpa {removidas}, mas minha mesa é pequena posso convidar duas pessoas ):")

message_10 = f"{convidados} nosso jantar ainda está de pé hein!"
print(message_10)

del convidados[0]
print(convidados)

del convidados[0] #errei um pouco nesse pois não me toquei que removendo 1 item da lista a lista atualizada tem apenas 1 iteme nao 2
print(convidados)