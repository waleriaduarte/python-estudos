# 4.6 – Números ímpares: Use o terceiro argumento da função range() para criar
# uma lista de números ímpares de 1 a 20. Utilize um laço for para exibir todos
# os números

#              range(início, fim, passo)
impares = list(range(1, 21, 2)) 
print(impares)

# 1 - início: começa a contar a partir do 1
# 21 - fim: o python vai parar antes do 21 (ou seja no 20)
# 2 - passo: em vez de ir de um em 1 (tipo 1, 2, 3...) ele pula de 2 em 2 (1, 3, 5...)