produtos = {
    "Ração Royal": 496.00,
    "Petisco de Atum": 25.00,
    "Shampoo banho": 45.00,
    "Cama": 120.00,
    "Coleira": 60.00
}

print("Valores dos produtos:")
for chave, valor in produtos.items():
    print(chave, "-", valor)
#2
cadastro = {
    "José Carlos": "jcarlos@gmail.com",
    "Dayse Melo": "dmelo@terra.com",
    "Ana Silva": "asilva@hotmail.com",
    "Fabio Moura": "fmoura@gmail.com",
    "Ivan Klouse": "iklouse@id.com.br",
    "Luisa Fontoura": "Lfontoura@bol.com.br"
}
busca = input("\nDigite o nome no cadastro: ")
if busca in cadastro:
    print("Email - ", cadastro[busca])
else:
    print("Contato não encontrado")

#3
produtos_de_casa = {
    "Escova": 32.00,
    "Sabonete": 8.50,
    "Luva": 27.00,
    "Pote de Ração": 48.50,
    "Mordedor": 15.60
}
print("\nProdutos cadastrados:")

for chave, valor in produtos_de_casa.items():
    print(chave, "-", valor)

#4
produtos_pet = {
    "Ração": 513.00,
    "Coleira de Passeio": 60.00,
    "Shampoo": 25.00,
    "Toca de Plástico": 105.00,
    "Cobertor": 86.00,
    "Serviço de banho": 120.00
}
while True:
    print("\nProdutos disponiveis: ", produtos_pet.keys())
    busca_pet = input("\nPesquise um produto ou 'fim': ")
    if busca_pet == "fim":
        break
    if busca_pet in produtos_pet:
        print("Produto encontrado, Valor:", produtos_pet[busca_pet])
    else:
        print("Produto não encontrado!")

#5
produtos_casa = {
    "Escova de Banho": 38.50,
    "Serviço de Banho": 125.00,
    "Luva": 32.00,
    "Petisco de cão": 55.00,
    "Cobertor Microfibra": 59.90
}
print("\n", produtos_casa)
del produtos_casa["Luva"]
print(produtos_casa)

#6
produtos_qtdEvalor = {
    "Ração": [2000, 495.00],
    "Escova": [50, 32.00],
    "Touca": [1500, 45.00],
    "Vasilha de Água": [375, 27.50],
    "Coleira": [400, 80.00]
}
for c,v in produtos_qtdEvalor.items():
    print(f"\nProduto: {c} | Quantidade: {v[0]} | Preço: {v[1]:.2f}")

#7
produtos_diversos = {
    "Agasalho Inverno": 58.50,
    "Cama Almofadada": 125.00,
    "Ração de 10 kg": 525.00,
    "Petisco de Gato": 28.50,
    "Escova de Banho": 46.00
}
for c, v in produtos_diversos.items():
    print(f"\nProduto: {c} | Valor: {v:.2f}")

#8
lista = {

}

while True:
    produto_lista = input("Digite para adicionar um produto ou 'fim': ")
    if produto_lista == "fim":
        break
    fornecedor_lista = input("Digite o Fornecedor: ")
    valor_lista = float(input("Digite o valor: "))
    lista.update({produto_lista:[fornecedor_lista,valor_lista]})

print("Lista completa:")
for pr, va in lista.items():
    print(f"\nProduto: {pr} | Forncedor: {va[0]} | Valor: {va[1]:.2f}")

#9
agenda = {}

while True:
    print("\n1 - Cadastrar")
    print("2 - Buscar")
    print("3 - Listar")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        agenda[nome] = telefone

    elif opcao == "2":
        nome = input("Nome para buscar: ")

        if nome in agenda:
            print("Telefone:", agenda[nome])
        else:
            print("Contato não encontrado")

    elif opcao == "3":
        for nome, telefone in agenda.items():
            print(nome, "-", telefone)

    elif opcao == "4":
        break

#10
estoque = {
    "acai_banana": [20, 15.00],
    "acai_morango": [15, 25.00],
    "acai_granola": [35, 17.00]
}

while True:
    print("\nProdutos disponíveis:")

    for produto, dados in estoque.items():
        print(produto, "- Estoque:", dados[0], "- Valor:", dados[1])

    pedido = input("\nDigite o produto ou 'fim': ")

    if pedido == "fim":
        break

    if pedido in estoque:
        quantidade = int(input("Quantidade: "))

        if quantidade <= estoque[pedido][0]:
            estoque[pedido][0] -= quantidade

            total = quantidade * estoque[pedido][1]

            print("Venda realizada")
            print("Total: R$", total)

        else:
            print("Estoque insuficiente")

    else:
        print("Produto não encontrado")