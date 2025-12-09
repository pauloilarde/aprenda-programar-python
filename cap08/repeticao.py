# repetições

# primeiro, código sem estruturas de repetição
# funciona, mas é difícil de manter

# valor_total_compra = 0
# valor_feijao = 5.5
# valor_arroz = 4
# valor_macarrao = 2

# produto = input('Digite o primeiro produto comprado (feijão, arroz, macarrão): ')

# if produto == 'feijão' :
#   valor_total_compra += valor_feijao
# elif produto == 'arroz':
#   valor_total_compra += valor_arroz
# elif produto == 'macarrão':
#   valor_total_compra += valor_macarrao


# produto = input('Digite o segundo produto comprado (feijão, arroz, macarrão): ')

# if produto == 'feijão' :
#   valor_total_compra += valor_feijao
# elif produto == 'arroz':
#   valor_total_compra += valor_arroz
# elif produto == 'macarrão':
#   valor_total_compra += valor_macarrao


# produto = input('Digite o terceiro produto comprado (feijão, arroz, macarrão): ')

# if produto == 'feijão' :
#   valor_total_compra += valor_feijao
# elif produto == 'arroz':
#   valor_total_compra += valor_arroz
# elif produto == 'macarrão':
#   valor_total_compra += valor_macarrao

# print(valor_total_compra)

# utilizando for
# exemplo simples, imprime 100 'Olá mundo'

# for contador in range(100):
#   print('Olá mundo')

# # imprimindo a variável contador 

# for contador in range(100):
#   print(contador)

# # para o caso acima, imprime de 0 a 99

# # exemplo concatenando string com a posição do contador
# for contador in range(50):
#   texto = 'Repetição n°: '
#   print( texto + str(contador))

# entendendo ideia de escopo

# print('Início do programa')

# for contador in range(30):
#   texto = 'Repetição n°: '
#   print(texto + str(contador))

# print('Fim do programa')

# transformando o código do supermercado
# valor_total_compra = 0
# valor_feijao = 5.5
# valor_arroz = 4
# valor_macarrao = 2

# for contador in range(3):
#   produto = input('Digite o código do produto (feijão, arroz, macarrão): ')

#   if produto == 'feijão' :
#     valor_total_compra += valor_feijao
#   elif produto == 'arroz':
#     valor_total_compra += valor_arroz
#   elif produto == 'macarrão':
#     valor_total_compra += valor_macarrao

# print(valor_total_compra)


# percorrendo string

# texto = 'Olá mundo'

# for letra in texto:
#   print(letra)

# questionário pg 157
# questão 3
# identificar quais trechos do código abaixo podem fazer parte de um escopo de repetição

# # código original
# nome_um = input('Digite o primeiro nome: ')
# nome_dois = input('Digite o segundo nome: ')
# nome_tres = input('Digite o terceiro nome: ')
# nome_quatro = input('Digite o quarto nome: ')

# nomes = nome_um + ' ' + nome_dois + ' ' + nome_tres + ' ' + nome_quatro

# print(f'Olá {nomes}')

# código corrigido
# nomes = ''
# for contador in range(4):
#   nome = input(f'Digite o {contador + 1}° nome: ')
#   nomes += (nome + ' ')

# print(f'Olá {nomes}')

# questionário pg 159

# questão 3
# qual a saída do algoritmo a seguir
# for contador in range(2, 10, 2):
#   print(contador)

# questão 4
# construir um algoritmo que exibe números ímpares entre 0 e 9
# versão simples: começar do 1 e avançar de 2 em 2
# print('Resolução 1')
# for x in range(1, 10, 2):
#   print(x)

# versão elaborada
# print('Resolução 2')
# for x in range(10):
#   if x % 2 == 1:
#     print(x)

# resolução livro
# print('Resolução livro')
# for x in range(10):
#   if x % 2 != 0:
#     print(x)

#  while - outra instrução de repetição

# contador = 1

# while contador <= 10:
#   print(contador)
#   contador += 1

# # o código abaixo gera um loop infinito
# texto = 'Olá mundo'

# while texto == 'Olá mundo':
#   print(texto)

# uma forma de quebrar o loop infinito
# modificando o valor da variável avaliada

# texto = 'Olá mundo'

# while texto == 'Olá mundo':
#   print(texto)
#   texto = input('Digite algum texto: ')

# se o usuário digitar 'Olá mundo' continua
# se digitar outra coisa, para

# código do caixa, agora com while

# valor_total_compra = 0
# valor_feijao = 5.5
# valor_arroz = 4
# valor_macarrao = 2
# produto = ''

# print('Bem vindo! Digite o nome do produto ou digite Sair para encerrar.')
# while produto != 'Sair':
#   if produto == 'Feijão':
#     valor_total_compra += valor_feijao
#   elif produto == 'Arroz':
#     valor_total_compra += valor_arroz
#   elif produto == 'Macarrão':
#     valor_total_compra += valor_macarrao
#   else:
#     print('Produto inválido')

#   produto = input('Produtos: Feijão, Arroz, Macarrão \n')
  

# print(valor_total_compra)


# questionário pg 164
# questão 2

# contador = 0
# while contador < 10:
#   if contador % 2 == 0:
#     print(contador)
#   contador += 1


# break e continue

# primeiro o break
# for contador in range(10):
#   if contador % 2 != 0: # condição verdadeira para números ímpares
#     print(contador)
#     break

# # agora o continue
# for x in range(10):
#   if x == 1 or x == 8:
#     continue
#   print(x)

# questionário pg 166
# questão 3
# qual saída do algoritmo a seguir

# for x in range(10):
#   if x == 2:
#     continue
#   if x == 5:
#     break
#   print(x)

# 0, 1, 3 e 4

# questão 4

# numero = int(input('Digite um número de 0 a 9: '))

# for x in range(10):
#   if x == numero:
#     break
#   print(x)

# contador = 0

# while contador < 10:
#   if contador == numero:
#     break
#   print(contador)
#   contador += 1


# repeições aninhadas

# qual a saída do código a seguir

# contador = 0
# while contador < 3:
#   outro_contador = -1
#   while outro_contador < 2:
#     print(outro_contador)
#     outro_contador += 1
#   contador += 1
#   print(contador)

# # alternativas
# # a) 0 -1 0 1 1 -1 0 1 2 -1 0 1
# #  b) -1 0 1 1 -1 0 1 2 -1 0 1 3
# #  c) -1 0 0 1 1 2


# misturando for com while

# for x in range(5):
#   contador = 0
#   while contador < 3:
#     print(contador)
#     contador += 1

# questionário pg 170

# contador = 2
# for x in range(2):
#   print(f'Laço for: {x}')
#   while contador > 0:
#     print(f'While: {contador}')
#     contador -= 1

# questão 3
# algoritmo com dois laços de repetição, um aninhado
# a repetição primária deve exibir valores pares
# e na segunda, valores ímpares
# cada uma deve ser repetida 5 vezes

# tentei fazer misturando for com while
# não consegui
# deixando o código para pensar onde errei depois

# for x in range(5):
#   contador = 1
#   while contador < 5:
#     if contador % 2 == 1:
#       print(contador)
#       contador += 1
      
#   if x % 2 == 0:
#     print(x)

# solução do código acima:
# perplexity: recuar indentação do if dentro do while
# a saída no console ficou confusa pra mim

for x in range(5):
  contador = 1
  while contador < 5:
    if contador % 2 == 1:
      print(contador)
    contador += 1
      
  if x % 2 == 0:
    print(x)

# solução livro
# for x in range(5):
#   if x % 2 == 0:
#     print(x)
#   for y in range(5):
#     if y % 2 != 0:
#       print(y)

# else junto com repetição
# já usamos else com if e com elif (decisão)
# veremos como usar com repetição

# versão 1: encontrar primeiro ímpar numa sequência
# for numero in range(2, 5, 2):
#   if numero % 2 != 0:
#     print('Número ímpar')
#     break

# versão 2: variável para informar caso não encontre ímpar

# possui_numero_impar = False

# for numero in range(2, 10, 1):
#   if numero % 2 != 0:
#     possui_numero_impar = True
#     print(f'Número ímpar encontrado: {numero}')
#     break

# if possui_numero_impar == False:
#   print('Não tem número ímpar')


# usando else com for

# for numero in range(2, 5, 2):
#   if numero % 2 != 0:
#     print(f'Número ímpar encontrado: {numero}')
#     break
# else:
#   print('Não tem número ímpar.')

# usando else com while
# letra = input('Digite uma letra: ')
# while letra != 'a' and letra != 'e' and letra != 'i' and letra != 'o' and letra != 'u':
#   letra = input('Digite uma letra: ')
# else:
#   print('Vogal encontrada')