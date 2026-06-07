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