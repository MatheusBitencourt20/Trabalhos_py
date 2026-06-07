arquivo = open('arqText.txt', 'w')

arquivo.write('Curso de Py \n')
arquivo.write('AbrirTexto')
arquivo.close()

#leitura do arquivo texto

leitura = open('arqText.txt', 'r')
print(leitura.read())
leitura.close()


# r = abre o arquivo somento para leitura(O arquivo ja deve existir)
# r+ = Abre o arquivo ja existente para a leitura e reescrita(Substituindo o que ja tinha no arquivo)
# w = Abre, caso ja exista, ou cria um novo arq para escrita
# w+ = Abre um arquivo para escrita e leitura, apagando o conteudo
# a = Abre um aqui para leitura e escrita no final e não apaga oq ja tinha
# a+ = Abre o arquivo para leitura e escrita no final dele