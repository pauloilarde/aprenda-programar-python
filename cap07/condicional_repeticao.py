# condicional

# print('Início do código')
# saldo = 150
# saque = int(input())

# if saque <= saldo:
#   saldo -= saque
#   print('Saque realizado com sucesso')

# print('Obrigado por usar nossos serviços')

# comentário: partes ignoradas pelo interpretador da linguagem
# massa = float(input())
# velocidade = float(input())
# # formula da energia cinética: EC = m x v² / 2
# energia = (massa * velocidade ** 2) / 2

# código abaixo com erro de lógica:
# a pessoa tem 50 reais na conta, 
# mas o programa não executa
# saldo = 50
# saque = 50

# if saque < saldo:
#   saldo -= saque
#   print('Saque realizado com sucesso')

# programa corrigido
# saldo = 50
# saque = 50

# if saque <= saldo:
#   saldo -= saque
#   print('Saque realizado com sucesso')

# código abaixo vai dar erro
# pois python não permite comparar string com number
# x = 4
# b = '3'

# if x > b:
#   print('Maior')

# TypeError: '>' not supported between instances of 'int' and 'str'


# nome = input()

# if nome == 'Ada Lovelace':
#   print('Primeira programadora da história!')

# cinema_aberto = True 

# if cinema_aberto == True:
#   print('Cinema aberto!')

# operador else
# print('Mini caixa eletrônico')

# saldo = int(input('Digite o saldo da conta: '))
# saque = int(input('Digite o valor a sacar: '))

# if saldo >= saque:
#   print('Saque realizado com sucesso.')
# else:
#   print('Saldo insuficiente para realizar a operação.')

# print('Obrigado por usar nosso serviço')

# questionário pagina 129
# questão 3
# escrever programa que calcula a média de um estudante 
# a partir de duas notas 
# e exibir aprovado (se a média for maior igual a 6) ou reprovado

# print('Calcular a média')

# nota_um = float(input('Digite a primeira nota: '))
# nota_dois = float(input('Digite a segunda nota: '))
# media = (nota_um + nota_dois) / 2

# if media >= 6:
#   print('Aprovado')
# else:
#   print('Reprovado')


# multiplas comparações
# operadores and e or

# operador and
# saldo = int(input('Digite o saldo bancário: '))
# saque = int(input('Digite o valor do saque: '))
# valor_sacado = 900 + saque 

# if saque > 0 and saldo >= saque and valor_sacado <= 1000:
#   # instruções para liberar dinheiro

# operador or
# if saque % 10 == 0 or saque % 20 == 0 or saque % 50 == 0:
#   # escopo saque

# combinando and e or
# if (saque % 10 == 0 or saque % 20 == 0 or saque % 50 == 0) and (saque > 0 and saldo >= saque and valor_sacado <= 1000):
#   # escopo do saque


# questionário pagina 133
# questão 3

# saque = 100
# saldo = 30
# valor_sacado = 90
# limite_diario = 200

# if saque <= saldo and valor_sacado + saque <= limite_diario:
#   print('Saque realizado')
# elif saque >= saldo or valor_sacado + saque > limite_diario:
#   print('Saque não pode ser realizado')
# else:
#   print('Nenhuma das ações será realizada') 


# condições complexas com elif

# print('Bem vindo ao caixa eletrônico')
# operacao = input('Digite a operação: Saque | Depósito ')

# if operacao == 'Saque':
#   print('Saque')
# elif operacao == 'Depósito':
#   print('Deposito')
# else:
#   print('Operação inexistente')


# juntando if, elif, else, e operadores

# print('Bem vindo ao caixa eletrônico')

# saldo = float(input('Digite o saldo da conta: '))
# saque = float(input('Digite o valor de saque: '))
# valor_sacado = 900 + saque # para simular algo próximo a (ou ultrapassando) mil reais

# if saque <= saldo and valor_sacado <= 1000:
#   print('Saque realizado com sucesso')
# elif saque <= saldo and valor_sacado > 1000:
#   print('Limite de saque excedido')
# else:
#   print('Saldo insuficiente')

# questionário pg 139 questão 3
# corrigir o código a seguir que mostra mensagem de acordo com o pokemon escolhido

# código do livro (com erro)
# pokemon = input("Digite o nome do Pokémon") 
# if pokemon == "Pikachu": 
#    print("elétrico") 
# else pokemon == "Squirtle": 
#    print("água") 
# elif: 
#    print("grama") 

# código corrigo por mim
# pokemon = input('Digite o nome do Pokémon: ')

# if pokemon == 'Pikachu':
#   print('Elétrico')
# elif pokemon == 'Squirtle':
#   print('água')
# elif pokemon == 'Bulbassauro':
#   print('grama')
# else:
#   print('Pokémon inválido')

#  questão 4

# numero = int(input('Digite um número: '))

# if numero == 0:
#   print('Número igual a zero')
# elif numero > 0:
#   print('Número positivo')
# else:
#   print('Número negativo')

# operador de expressão condicional
# serve para simplificar o if..else
# código padrão if else
# numero = int(input('Digite um número: '))

# if numero > 4:
#   print('Numero maior que 4')
# else:
#   print('Número não é maior que 4')

# refatorando
# numero = int(input('Digite um número: '))
# print('Número maior que 4') if numero > 4 else print('Número não é maior que 4')

# agora meu exemplo com sintaxe padrão
# numero = int(input('Digite um número: '))

# if numero % 2 == 0:
#   print('Número par.')
# else:
#   print('Número ímpar.')

# refatorando meu exemplo
numero = int(input('Digite um número: '))

print('Número par') if numero % 2 == 0 else print('Número ímpar')