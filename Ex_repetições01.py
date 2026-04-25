#Ex1
contagem = 10
for i in range(10):
    print(contagem)
    contagem -=1
    if contagem == 0:
        print("FOGO!")

#Ex2
numero = int(input("Digite um número inteiro positivo: "))
soma = 0
for n in range(2, numero + 1, 2):  
    soma += n
print("A soma dos números pares é:", soma)

#Ex3
numero_secreto = id(object()) % 100 + 1
tentativas = 0
acertou = False
print("Jogo de Adivinhação!")
print("Tente adivinhar o número entre 1 e 100.")
while not acertou:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1
    if palpite < numero_secreto:
        print("O número é MAIOR!")
    elif palpite > numero_secreto:
        print("O número é MENOR!")
    else:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        acertou = True

#Ex4
numero_fatorial = int(input("Digite um número inteiro positivo: "))
fatorial = 1
contador = numero_fatorial
while contador > 0:
    fatorial *= contador
    contador -= 1
print(f"O fatorial de {numero_fatorial} é: {fatorial}")

#Ex5
cont = 0
soma_numero = 0
while True:
    num = int(input("Digite um numero: "))
    if num == 0:
        break
    cont += 1
    soma_numero = soma_numero + num
print(f"A soma de todos os numeros é: {soma_numero}")

#Ex6
n = int(input("Digite a quantidade de termos: "))
a = 0
b = 1

sequencia = 0

print("Sequência de Fibonacci:")
while sequencia< n:
    print(a, end=" ")
    proximo = a + b
    a = b
    b = proximo
    sequencia += 1

#Ex7
soma_notas = 0
quantidade = 0
nota = float(input("\n Digite a sua nota(-1 para sair): "))

while nota != -1:
    soma_notas += nota
    quantidade += 1
    nota = float(input("Digite a sua nota(-1 para sair): "))
if quantidade > 0:
    media = soma_notas / quantidade
    print(f"Média das notas: {media}")
else:
    print("Nenhuma nota foi informada.")

#Ex8
print("-------------------------------------")
print("        CARDAPIO LANCHONETE          ")
print("-------------------------------------")
print("CODIGO     PRODUTO             PREÇO(UNIDADE)")
print("100        COXINHA FRANGO      R$ 0,85")
print("101        BOLINHA QUEIJO      R$ 0,85")
print("102        KIBE                R$ 0,95")
print("103        ESFIRRA CARNE       R$ 0,95")
print("104        LANCHE NATURAL      R$ 8,00")
print("105        BEIRUTE             R$ 15,00")
print("106        REFRIGERANTE        R$ 5,50")
print("-------------------------------------")
while True:
    cliente = input("Digite o nome do cliente: ")
    total = 0
    itens = []
    while True:
        pedido = int(input("Informe o seu pedido atraves do codigo do produto: "))
    
        if pedido == 100:
            produto = "Coxinha de frango"
            preço = 0.85
        elif pedido == 101:
            produto = "Bolinha de queijo"
            preço = 0.85
        elif pedido == 102:
            produto = "Kibe"
            preço = 0.95
        elif pedido == 103:
            produto = "Esfirra de carne"
            preço = 0.95
        elif pedido == 104:
            produto = "Lanche Natural"
            preço = 8.00
        elif pedido == 105:
            produto = "Beirute"
            preço = 15.00
        elif pedido == 106:
            produto = "Refrigerante"
            preço = 5.50
        else:
            print("Esse codigo não existe!")
            continue
        qtd = int(input("Informe a quantidade: "))
        subtotal = preço*qtd
        total += subtotal
        itens.append((pedido, qtd, subtotal))

        print(f"{pedido} X {qtd} = {subtotal:.2f}")
        continuar = input("Deseja continuar s/n: ").lower()
        if continuar != "s":
            break

    print("\n Resumo do pedido")
    print(f"Nome: {cliente}")
    for pedido, qtd, subtotal in itens:
        print(f"{pedido} X {qtd} = {subtotal:.2f}")
    print(f"Total: {total}")

    novo_cliente = input("Deseja fazer um novo pedido s/n: ")
    if novo_cliente != "s":
        print("Obrigado pela preferencia, Volte sempre!")
        break