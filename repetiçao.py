# con = 1 #con é o nome da varial que fara os loops
# while con <= 10:
#     while:    #significa 'enquanto
#     print(con, "x 5 = ", con * 5)
#     con = con + 1

# #A diferença de while para o for é basicamente que o while não temos certeza quantas vezes o loop ira executar ou quando a condiçao não sera mais atendida, enquanto o for temos um limite ou uma referencia, como uma lista

# while True: #a cond true faz o codigo repetir até que a cond seja atendida, no caso até o usuario colocar um numero impar
#    numero = int(input('Digite um numero par: '))
#    if numero % 2 == 0:
#        print('Voce digitou um numero par. Obrigado!')
#        break #serve para parar o codigo no momento que o cond seja feita
#     else:
#        print('Voce Digitou um numero impar! Seu burro')

# numeros = [5, 8, 2, 9, 0, 1, 3, 4]
# for n in numeros:
#    if n % 2 != 0:
#        continue #sem esse continue o loop iria para no primeiro numero par, mas ela faz continuar e ir para o proximo numero
#    print(f"O numero {n} é par")

# dados = {"nome":"Lan Code", "Inscritos":5000, "Categoria":"Programção"}
# for c, v in dados.items(): #para cada chave(c) e valor(v) dos itens do dicionario ele ira executar o loop
#    print(f"{c}: {v}")#Ele ira printar primeiro as chave e depois os valores do dicionario que esta separado pelas virgulas
# #para aparecer somente as chaves é só trocar o .item() por .keys() e tirar o v
# #para aparecer somente os valores é só trocar o .item() por .values() e tirar o c

# num = int(input("Digite um numero: "))
# cont = 1
# while cont <= 10:
#    resul = num * cont
#    print (f"{cont} x {num}= {resul}")
#    cont += 1

# palavra = str(input("Digite uma palavra: ").lower())#.lower deixa tudo maiusculo
# cont = 0
# indice = 0
# while indice < len(palavra): #percorre cada letra
#    if palavra[indice] in "aeiou": #verifica se é vogal
#        cont += 1 #soma quando encontra uma vogal
#    indice += 1
# print(f'quantidade de vogais: {cont}')

# palavra = str(input("Digite uma palavra: "))
# cont = 0
# for l in palavra:
#    if l in "aeiou":
#        cont += 1
# print(f"A sua palavra tem {cont} vogais")

# for num in range(1, 101):
#    print(f"\ntabuada do {num}")

#    for i in range(1, 11):
#        resul = num*i
#        print(f"{num} x {i} = {resul}")