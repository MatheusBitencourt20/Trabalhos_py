#Ex1

lista_original = [1, 2, 3, 4, 5]
lista_invertida = lista_original[::-1]

print(f"Lista Original: {lista_original}")
print(f"Lista Invertida: {lista_invertida}")

#Ex2

numeros = []
contador2 = 1

print("--- Digite 10 números inteiros ---")


while contador2 <= 10:
    item = int(input(f"Digite o {contador2}º número: "))
    numeros.append(item) 
    contador2 = contador2 + 1

maior_valor = max(numeros)
menor_valor = min(numeros)

print("\n" + "="*30)
print(f"Lista completa: {numeros}")
print(f"O MAIOR número é: {maior_valor}")
print(f"O MENOR número é: {menor_valor}")
print("="*30)

#Ex3
lista_doces = []
contador3 = 1

print("--- Digite 10 nomes de doces (apenas letras) ---")


while contador3 <= 10:
    doce = input(f"Digite o {contador3}º doce: ").strip()

    if doce.replace(" ", "").isalpha():
        lista_doces.append(doce)
        contador3 = contador3 + 1
    else:
        print("Erro: Digite apenas letras (números e símbolos não são permitidos).")

lista_doces.sort()

print("\n" + "="*30)
print("LISTA DE DOCES ORDENADA:")
print("-" * 30)
for item in lista_doces:
    print(f"- {item}")
print("="*30)

#Ex4
faturas = []
contador4 = 1

print("--- Lançamento de Faturas ---")
799
while contador4 <= 5:
    valor = float(input(f"Digite o valor da {contador4}ª fatura: R$ "))
    faturas.append(valor)
    contador4 = contador4 + 1

total_bruto = sum(faturas)
desconto = total_bruto * 0.05  
total_com_desconto = total_bruto - desconto

print("\n" + "="*35)
print("RESUMO FINANCEIRO")
print("-" * 35)
print(f"Total Bruto (5 faturas): R$ {total_bruto:.2f}")
print(f"Desconto (5%):          R$ {desconto:.2f}")
print(f"Total a Pagar:          R$ {total_com_desconto:.2f}")
print("="*35)

#Ex5

lista = [1, "f", "data", "g", 78, 32, "OMG", 100, "2B", 3, 3, "Hi Barbie!", "Hi Ken!"]

print(f"a) Tamanho: {len(lista)} | Itens: {lista}")


lista.append("Novo Item")
print(f"b) Após append: {lista}")


lista.insert(0, "Primeiro")
print(f"c) Após insert(0): {lista}")

removido = lista.pop(4)
print(f"d) Item removido: {removido} | Lista: {lista}")

quantidade_tres = lista.count(3)
print(f"e) O número 3 aparece {quantidade_tres} vezes.")

indice_barbie = lista.index("Hi Barbie!")
print(f"f) O índice de 'Hi Barbie!' é: {indice_barbie}")

lista.reverse()
print(f"g) Lista invertida: {lista}")

copia_lista = lista.copy()
print(f"h) Cópia criada com sucesso: {copia_lista}")


nova_lista = ["Finish", "Him", "Her", 365]
lista.extend(nova_lista)
print(f"i) Após extend: {lista}")

#
print(f"j) Novo tamanho: {len(lista)} | Itens finais: {lista}")