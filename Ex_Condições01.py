#Ex1
numero = float(input("DIgite um numero qualquer: "))
if numero > 0:
    print("Seu numero é Positivo!")
elif numero < 0:
    print("Seu numero é negativo!")
else:
    print("Seu numero é 0!")

#Ex 2
numero2 = float(input("Digite um numero que seje multiplo de 3 ou 5: "))
if numero2 % 3 == 0:
    print("O numero é multiplo de 3")
elif numero2 % 5 == 0:
    print("Seu nuemro é multiplo de 5")
else:
    print("Seu numero não é multiplo de 3 ou de 5!")

#Ex 3
lado1 = float(input("Digite o tamanho de um lado do triangulo: "))
lado2 = float(input("Digite o tamanho de um lado do triangulo: "))
lado3 = float(input("Digite o tamanho de um lado do triangulo: "))
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    if lado1 == lado2 == lado3:
        print("É um triangulo Equilatero!")
    elif (lado1 == lado2) or (lado1 == lado3) or (lado2 == lado3):
        print("Seu triangulo é Isosceles!")
    else:
        print("Seu triangulo é um Escaleno!")
else:
    print("Não da pra fazer um triangulo com esses valores")


#Ex 4
senha = input("Digite a sua Senha(Ela precisa ter uma letra maiúscula, uma letra minúscula, um número e um caractere especial): ")
tem_maiuscula = any(c.isupper() for c in senha)
tem_minuscula = any(c.islower() for c in senha)
tem_numero = any(c.isdigit() for c in senha)
tem_especial = any(c in "!@#$%^&*" for c in senha)

if (len(senha) >= 8 and tem_maiuscula and tem_minuscula 
    and tem_numero and tem_especial):
    print("Senha válida!")
else:
    print("Senha inválida! A senha deve:")
    
    if len(senha) < 8:
        print("- Ter pelo menos 8 caracteres")
    if not tem_maiuscula:
        print("- Ter pelo menos uma letra maiúscula")
    if not tem_minuscula:
        print("- Ter pelo menos uma letra minúscula")
    if not tem_numero:
        print("- Ter pelo menos um número")
    if not tem_especial:
        print("- Ter pelo menos um caractere especial (!@#$%^&*)")

#Ex 5
dia = int(input("Digite um dia: "))
mes = int(input("Digite um mes: "))
ano = int(input("Digite um ano: "))
if mes > 12:
    print("Esse mes não é valido")
elif dia > 31:
    print("Esse dia não existe")
else:
    print(f"{dia}/{mes}/{ano}")


#Ex 6
nome = str(input("Digite seu nome: "))
idade = int(input("Digite sua idade: "))
if idade < 16:
    print(f"{nome}, você NÃO pode votar.")
elif 16 <= idade < 18 or idade > 70:
    print(f"{nome}, seu voto é FACULTATIVO.")
else:
    print(f"{nome}, seu voto é OBRIGATÓRIO.")


#Ex 7
nome_motorista = str(input("Digite seu nome: "))
carteira = str(input("Digite a Letra de Categoria da sua Habilitação: "))
carteira_motorista = carteira.upper()
if carteira_motorista == "A":
    print(f"{nome_motorista}, voce pode dirigir Motos e Triciculos!")
elif carteira_motorista == "B":
    print(f"{nome_motorista}, voce pode dirigir Carros de Passeios!")
elif carteira_motorista == "C":
    print(f"{nome_motorista}, voce pode dirigir veiculos de carga acima de 3,5 ton!")
elif carteira_motorista == "D":
    print(f"{nome_motorista}, voce pode dirigir veiculos com mais de 8 passageiros!")
elif carteira_motorista == "E":
    print(f"{nome_motorista}, voce pode dirigir veiculos com unidade acoplada acima de 6 ton!")
else:
    print(f"{nome_motorista}, essa carteira não é valida!")


#Ex 8
nome_horario = str(input("Qual seu nome?: "))
horario = float(input("Que horas são?(0-24): "))
if 6 <= horario < 12:
    print(f"Bom dia {nome_horario}")
elif 12 <= horario <= 18:
    print(f"Boa tarde {nome_horario}")
elif 18 <= horario <= 24:
    print(f"Boa noite {nome_horario}")
elif 0 <= horario <= 5:
    print(f"Durma bem {nome_horario}")

#Ex 9
semana = int(input("Digite um numero de 1 a 7: "))
if semana == 1:
    print("Domingo")
elif semana == 2:
    print("Segunda-feira")
elif semana == 3:
    print("Terça-feira")
elif semana == 4:
    print("Quarta-feira")
elif semana == 5:
    print("Quinta-feira")
elif semana == 6:
    print("Sexta-feira")
elif semana == 7:
    print("Sabado")
else:
    print("Não é nenhum dia da semana")