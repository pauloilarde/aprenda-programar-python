# manipular strings
#  count

# texto_um = 'olá mundo'
# ocorrencias = texto_um.count('o')
# pesquisa = texto_um.find('m')
# print(ocorrencias)
# print(pesquisa)

# texto_dois = 'texto, entre, vírgulas'
# texto_dividido = texto_dois.split(',')
# print(texto_dividido)

# funções matemáticas
# import math

# numero_arredondado = math.ceil(3.6)
# print(numero_arredondado)
# # 4

# numero_fatorial = math.factorial(5)
# print(numero_fatorial)
# # 120

# numero_absoluto = math.fabs(-2)
# print(numero_absoluto)
# # 2.0

# numero_potencia = math.pow(2,2)
# print(numero_potencia)
# # 4.0

# numero_raiz = math.sqrt(9)
# print(numero_raiz)
# # 3.0

# # usando f-strings
# print(f'A raiz quadrada de nove é: {math.sqrt(9)}')
# # A raiz quadrada de nove é: 3.0

# criação de funções - pg 195

# declaração
# def dizer_ola():
#   print('Olá mundo')

# # chamada da função
# dizer_ola()

# chamando uma função a aprtir de outra

# def dizer_ola():
#   print('Olá, mundo!')

# def saudar():
#   dizer_ola()
#   print('Outro texto')

# saudar()


# passagem de parâmetros

# def dizer_ola(nome):
#   print('Olá', nome)

# dizer_ola('Paulo')

# # a linha abaixo dá erro, pois a variável nome só é criada quando a função é executada
# # print(nome)
# NameError: name 'nome' is not defined. Did you mean: 'None'?
# # a linha abaixo dá erro, pois a função requer parâmetro para funcionar
# dizer_ola()
# TypeError: dizer_ola() missing 1 required positional argument: 'nome'

# podemos passar mais de um parâmetro
# o livro menciona parâmetros do tipo posicionais - pesquisar isso

# def dizer_ola(nome, sobrenome):
#   print('Olá', nome, sobrenome)

# dizer_ola('Paulo', 'Ilarde')

# # Olá Paulo Ilarde

# parâmetros keyword

# def dizer_ola(nome, sobrenome):
#   print('Olá', nome, sobrenome)

# dizer_ola(sobrenome='Nascimento', nome = 'Paulo')

# Olá Paulo Nascimento

# parâmetros com valores padrão
# define valor dos parâmetros caso chame a função que precisa de parâmetro, mas sem passar nada

# def dizer_ola(nome = 'Mundo'):
#   print('Olá', nome)

# dizer_ola('Paulo') # Olá Paulo
# dizer_ola() # Olá Mundo


# retorno de função
# texto_digitado = input('Digite um texto: ')
# print(f'O usuário digitou: {texto_digitado}')

# def dizer_ola(nome_usuario):
#   texto_base = 'Olá '
#   concatenacao = texto_base + nome_usuario
#   return concatenacao

# saudacao = dizer_ola('Paulo')

# saudacao = saudacao + '!'

# print(saudacao)

# saudacao_dois = dizer_ola('Gabriel')

# saudacao_dois = saudacao_dois + '?'

# print(saudacao_dois)


# diferentes retornos
# def dizer_ola(nome_usuario):
#   texto_base = 'Olá '
#   concatenacao = texto_base + nome_usuario

#   if nome_usuario == 'Gabriel':
#     return concatenacao + '!'
#   elif nome_usuario == 'Leonardo':
#     return concatenacao + '?'
  
#   return concatenacao

# saudacao = dizer_ola('Paulo')
# print(saudacao)
# saudacao_dois = dizer_ola('Gabriel')
# print(saudacao_dois)
# saudacao_tres = dizer_ola('Leonardo')
# print(saudacao_tres)



# # cuidado ao alterar funções

# # declaração da função, funcionou
# # def dizer_ola(nome):
# #   print('Olá', nome)

# # dizer_ola('Paulo')

# # alterando a função,
# # acrescentando um parâmetro
# def dizer_ola(nome, sobrenome):
#   print('Olá', nome, sobrenome)

# # chamando a função sem sobrenome
# dizer_ola('Paulo')
# # dá erro
# # TypeError: dizer_ola() missing 1 required positional argument: 'sobrenome'


# escopo e tempo de vida das variáveis
# o código a seguir dará erro

# def apresentar_numero():
#   numero = 3
#   print(numero)

# apresentar_numero()
# print(numero)

# NameError: name 'numero' is not defined


# # escopo global
# # código acima com variação que fará funcionar

# numero = 3
# def apresentar_numero():
#   numero = 2
#   print(numero)

# apresentar_numero() # 2
# print(numero) # 3


# alterando escopo
#  usando variável global dentro de função

# numero = 3

# def apresentar_numero():
#   global numero
#   print(numero)
#   numero = 2
#   print(numero)

# apresentar_numero()
# print(numero)


# funções lambda

# somando dois números com função tradicional
# def somar_dois_numeros(numero_um, numero_dois):
#   return numero_um + numero_dois

# soma = somar_dois_numeros(3, 12)
# print(soma)

# somando dois númeross com lambda
# somar = lambda numero_um, numero_dois: numero_um + numero_dois

# resultado = somar(2, 2)

# print(resultado)


# # passando função lambda como parâmetro para outra função
# somar = lambda numero_um, numero_dois: numero_um + numero_dois

# def multiplicar_por_dois(funcao_somar, numero):
#   resultado_multiplicacao = funcao_somar(numero, numero)
#   return resultado_multiplicacao

# resultado = multiplicar_por_dois(somar, 5)
# print(resultado)

def dizer_ola(nome):
    saudacao =  f'Olá {nome}'
    return saudacao 

texto = dizer_ola('Bill Gates')
print(texto)
