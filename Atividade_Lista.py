#!
pets = ['cachorro', 'gato', 'papagaio', 'hamster', 'coelhos', 'peixes']
for i in pets:
    print(i)


#2
nome_pets = ["bingo", "sabrino", "kiko", "princesa", "bobby"]
usuario = input("Digite o nome do seu pet: ")
achou=False
for e in range(len(nome_pets)):
    if nome_pets[e] == usuario:
        print(f"Seu pet esta na posição: {e+1}")
        achou=True
        break
    else:
        print("Animal não encontrado")

#3
produtos = ["Ração Aracanine para cães adultos", "Semente de girassol Viridian", "Ração Meowth para gatos filhotes", "Biscoito Persian", "Ração Ratata para hamster", "Alimento para peixes Magikarp"]
a = 0
while a < len(produtos):
    print(a, "-", produtos[a])
    a += 1
indice = int(input("Digite o índice do produto: "))
if indice >= 0 and indice < len(produtos):
    print("Produto selecionado:", produtos[indice])
else:
    print("Índice inválido")

#4
mercado = []
while True:
    compras = input("Produto: ")
    if compras == "fim":
        break
    quantidade=int(input("Digite a quantidade: "))
    preço = float(input("Digite o preço do produto: R$ "))
    mercado.append([compras, quantidade, preço])
soma = 0
for u in mercado:
    print(f"{compras} x {quantidade} x {preço}")
    soma += u[1] * u[2]
print(f"Total: {soma}")

#5
ultimo = 10
fila = list(range (1, ultimo +1))
while True:
    print("\nTem %d cliente na fila" % len(fila))
    print("Fila atual: ", fila)
    print("Digite F para adicionar, S para sair e A para atender")
    operação = input("Digite a operação: ").upper()
    if operação == "A":
        if (len(fila))>0:
            atendido = fila.pop(0)
            print("Cliente %d atendido" % atendido)
        else:
            print("Ninguem na fila")
    elif operação == "F":
        ultimo +=1
        fila.append(ultimo)
    elif operação == "S":
        break
    else:
        print("Operação invalida")

#6
estoque = ["produto1", "produto2", "produto3"]
print("itens no estoque: ")
for i in estoque:
    print(i)


# 7

pets = []


pets.append("Rex")
pets.append("Mimi")
pets.append("Thor")
pets.append("Luna")
pets.append("Mel")

print("Lista de pets:")

for pet in pets:
    print(pet)

pets_removidos = []

while len(pets) > 0:
    removido = pets.pop()
    pets_removidos.append(removido)

print("\nPilha pets_removidos:")
for pet in pets_removidos:
    print(pet)

while len(pets_removidos) > 0:
    recuperado = pets_removidos.pop()
    pets.append(recuperado)

print("\nPets recuperados:")
for pet in pets:
    print(pet)

#8
historio = []
while True:
    add_historico = input("Digite oque voce deseja pesquisar na PetPallet (S para sair): ")
    if add_historico == "S":
        break
    historio.append(add_historico)
for e in historio:
    print(e)

#9
pedidos = []
while True:
    print(pedidos)
    operação = input("Operações: A(entregar pedido), B(Fazer novo pedido), C(Sair)").upper()
    if operação == "B":
        add_pedidos = input("Pedido: ")
        pedidos.append(add_pedidos)
    elif operação == "A":
        if(len(pedidos))>0:
            atendido = pedidos.pop(0)
            print("Cliente atendido!")
        else:
            print("Sem niguem para atender :c")
    elif operação == "C":
        print(pedidos)
        break
    else:
        print("Operação invalida!")


# 10



estoque_racao = 1
qtda_estoque = list(range(1, estoque_racao + 1))

while True:
    opEstoque = input("D para adicionar, X para excluir do estoque, E para terminar: ").upper()
    print("Estoque atual:", qtda_estoque)
    if opEstoque == "D":
        estoque_racao += 1
        qtda_estoque.append(estoque_racao)
    elif opEstoque == "X":
        if len(qtda_estoque) > 0:
            removido = qtda_estoque.pop()
            print("Item removido:", removido)
        else:
            print("Estoque vazio!")
    elif opEstoque == "E":
        print("Estoque final:", qtda_estoque)
        break
    else:
        print("Operação inválida!")


    