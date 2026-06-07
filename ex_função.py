# 1
def validar_senha(senha):
    if len(senha)<8:
        return False
    maiuscula = any(c.isupper() for c in senha)
    minuscula = any(c.islower() for c in senha)
    numero = any(c.isdigit() for c in senha)

    return maiuscula and minuscula and numero

senha=input("Digite sua senha de 8 digitos, 1 numero e 1 letra maiuscula: ")

if validar_senha(senha):
    print("Senha valida!")
else:
    print("Senha invalida!")

# 2
def valor_subtotal(dolar, cotaçao=5.04):
    valor_reais = dolar * cotaçao
    taxa = valor_reais * 1.35
    valor_final = taxa * 0.90

    return valor_final

produtos = {
    "Garrafa Térmica Vandley 400ml": 50.95,
    "FigureArt Luffy G5": 1567.99,
    "Notebook Chucha 666 15": 2690.00,
    "Servidor Topzera 451XXWTop": 18699.41,
    "Capa de Celular Celulose Higiênica Não Corrosível": 0.65
}

for produto, valor in produtos.items():
    valor_final = valor_subtotal(valor)

    print(f"Produto: {produto}")
    print(f"Valor original em dólar: US$ {valor:.2f}")
    print(f"Valor final em reais: R$ {valor_final:.2f}")
    print("-" * 50)


#3
def calcular_total(qtd_ingressos):
    valor_ingresso = 120.76
    total = qtd_ingressos * valor_ingresso

    
    if qtd_ingressos > 7:
        total *= 0.95

    return total

confirmados = 4
max_ingressos = 10

qtd = int(input("Digite a quantidade de ingressos que Josh deseja comprar: "))

if qtd < confirmados:
    print(f"Erro: é necessário comprar pelo menos {confirmados} ingressos.")
elif qtd > max_ingressos:
    print(f"Erro: não é permitido comprar mais de {max_ingressos} ingressos.")
else:
    total_pagar = calcular_total(qtd)

    print("\n===== RESUMO DA COMPRA =====")
    print(f"Quantidade de ingressos: {qtd}")
    print(f"Valor do ingresso: R$ 120.76")

    if qtd > 7:
        print("Desconto aplicado: 5%")

    print(f"Valor total a pagar: R$ {total_pagar:.2f}")

#4
nome_signos=[]
for i in range(12):
    ins_sig=input(f"Digite o nome do {i+1}º signo: ")
    nome_signos.append(ins_sig)
print(nome_signos)
def signo():
    posição=int(input("Digite a posição do seu signo(1 a 12): "))
    if posição >= 1 and posição <= 12:
        print("Seu signo é ", nome_signos[posição -1])
    else:
        print("Numero invalido")

signo()

#5
def conversão(numero, operação):
    if operação == 1:
        print("binario: ", bin(numero))
    elif operação == 2:
        print("Octal: ", oct(numero))
    elif operação == 3:
        print("Hexad: ", hex(numero))
    else:
        print("operação não disponivel!")

num = int(input("Digite um número inteiro na base 10: "))

print("\nEscolha a conversão:")
print("1 - Binário")
print("2 - Octal")
print("3 - Hexadecimal")

op = int(input("Digite a opção desejada: "))

conversão(num, op)

#6
def calcular_custo(uva, barril, levedura, quimico):

    total = (32 * uva) + (3 * barril) + (150 * levedura) + (100 * quimico)

    return total


narnia = calcular_custo(350, 1500, 429.90, 345)

southtown = calcular_custo(450, 1250, 400, 621)

ashura = calcular_custo(250, 1000, 350, 752)

print("Custo da receita no Mercado Nárnia: R$", narnia)
print("Custo da receita no Mercado SouthTown: R$", southtown)
print("Custo da receita no Mercado Ashura: R$", ashura)

#7
Caminha_lista=[10,20,40,55,60,70,5]
print("O menor numero é: ", min(Caminha_lista))

#8
def num_vagais(texto):
    vagais = "aeiouAEIOU"
    contador =0
    for letra in texto:
        if letra in vagais:
            contador +=1
    return contador
def str_invertida(texto):
    return texto[::-1]
palavra = input("Digite a palavra: ")
print("numero de vogais: ", num_vagais(palavra))
print("Palavra invertida: ", str_invertida(palavra))

#9
def palindromo(palavra):
    palavra = palavra.lower()
    if palavra == palavra[::-1]:
        return True
    else:
        return False
texto = input("Digite uma palavra palíndromo: ")
resultado = palindromo(texto)
print(resultado)

#10
def fatorial(numero):

    resultado = 1

    for i in range(1, numero + 1):
        resultado = resultado * i

    return resultado

num = int(input("Digite um número: "))

print("Fatorial:", fatorial(num))