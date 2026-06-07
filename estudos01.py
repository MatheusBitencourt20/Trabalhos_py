print ('****************************')
print ('      Notas dos alunos      ')
print ('****************************')

print ('Digite a sua nota 1: ')
n1 = float(input())
print ('Digite a sua nota 2: ')
n2 = float(input())
print ('Digite a sua nota 3: ')
n3 = float(input())
print ('Digite a sua nota 4: ')
n4 = float(input())

media = (n1 + n2 + n3 + n4) / 4
print ('A sua media do ano é: ', media)
print ('Para passar de ano, a sua media tem que ser maior ou igual a 7.0')
if media >= 7.0:
    print ('Parabéns, voce conseguiu passar de ano!')
else:    print ('Infelizmente voce não conseguiu passar de ano, tente novamente no próximo ano!')

#exercio da pagina 47 do livro logica de programação: construção de algoritmos
print ('****************************')
print (' Calculo para projeto de pintura')
print ('****************************')

print ('Digite a largura da parede: ')
largura = float(input())
print ('Digite a altura da parede: ')
altura = float(input())
area = largura * altura
litro = area  / 3
qtda= litro / 5
custo = qtda * 50
print ('A quantidade de tinta necessária para pintar a parede é: ', litro, 'litros')
print ('A quantidade de latas de tinta necessárias para pintar a parede é: ', qtda, 'latas')
print ('O custo total para pintar a parede é: R$', custo)

#calculo volume de uma esfera
print ('****************************')
print (' Calculo do volume de uma esfera')
print ('****************************')

print ('Qual é o tamanho da sua esfera em cm(bola, copo, etc)?: ')
diametro = float(input())
raio = diametro / 2
pi = 3.14
volume = (4/3) * pi * raio ** 3
print ('O raio da sua esfera é: ', raio)
print (' O volume da sua esfera é: ', volume)

#calculo raizes de uma equação do segundo grau
print ('****************************')
print (' Calculo das raizes de uma equação do segundo grau')
print ('****************************')

print ('Digite o primeiro valor: ')
a = float(input())
print ('Digite o segundo valor: ')
b = float(input())
print ('Digite o terceiro valor: ')
c = float(input())
delta = b ** 2 - 4 * a * c
print ('O valor de delta é: ', delta)
if delta < 0:
    print ('A equação não possui raizes reais')
elif delta == 0:
    raiz = -b / (2 * a)
    print ('A equação possui uma raiz real: ', raiz)
else:
    raiz1 = (-b + delta ** 0.5) / (2 * a)
    raiz2 = (-b - delta ** 0.5) / (2 * a)
print ('A equação possui duas raizes reais: ', raiz1, 'e', raiz2)