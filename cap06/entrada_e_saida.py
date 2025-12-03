# nome = input()
# saudacao = "Olá " + nome

# numero_um = input()
# numero_dois = input()

# numero_um = input('Digite o primeiro número: ')
# numero_dois = input('Digite o segundo número: ')

# nome = input('Digite seu primeiro nome: ')
# sobrenome = input('Digite seu segundo nome: ')
# nome_completo = nome + sobrenome

# todo input vem como string
# tentar somar strings ele as junta / concatena
# numero_um = input() -> exemplo digitou 2
# numero_dois = input() -> exemplo digitou 3
# soma = numero_um + numero_dois -> 23
# subtracao = numero_um - numero_dois
# tentar subtrair strings dá erro
# Traceback (most recent call last):
#   File "/home/paulo/aprenda-programar-python/cap06/entrada_e_saida.py", line 19, in <module>
#     subtracao = numero_um - numero_dois
# TypeError: unsupported operand type(s) for -: 'str' and 'str'
# para fazer cálculo precisa converter o tipo

# numero_string = input('Digite o primeiro número: ')
# numero_inteiro = int(numero_string)
# subtracao = numero_inteiro - 1
# print(numero_string)
# print(numero_inteiro)
# print(subtracao)

# numero_um = input()
# numero_dois = input()
# resultado_soma = int(numero_um) + int(numero_dois)
# resultado_soma_texto = str(resultado_soma)
# mensagem = 'O resultado da soma é: ' + resultado_soma_texto
# print(mensagem)

# texto = "Olá mundo!"

# print(texto)
# print(2)
# print(True)

# print('O número', 4, 'é um número par e o número', 5, 'é impar')

# numero_um = input()
# numero_dois = input()
# resultado_soma = int(numero_um) + int(numero_dois)
# resultado_soma_texto = str(resultado_soma)
# mensagem = 'O resultado da soma é: ' + resultado_soma_texto
# print(mensagem)

# nome = input()
# print('Olá ' + nome + ', seja bem vindo(a)!')
# print(f'Olá {nome}, seja bem vindo(a)')

# numero = 2
# print(f'Este é o número: {numero} ')

numero = 2.345678
print(f'Este é o número com 2 casas decimais: {numero:.2f} ')
print(f'Este é o número com 3 casas decimais: {numero:.3f} ')