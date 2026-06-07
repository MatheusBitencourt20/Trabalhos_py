def calcular_imposto(valor):
    if valor < 1000:
        imposto = valor * 0.1
    elif valor < 2000:
        imposto = valor * 0.13
    else:
        imposto = valor * 0.2

    return imposto


preco_produto1 = float(input("Preço do produto: "))
preco_produto2 = float(input('Preço do produto 2: '))
imposto_produto1 = calcular_imposto(preco_produto1)
imposto_produto2 = calcular_imposto(preco_produto2)
print(f"{imposto_produto1} valor do imposto do primeiro produto")
print(f"{imposto_produto2} valor do imposto do segundo produto")