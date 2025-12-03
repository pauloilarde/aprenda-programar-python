# Primeiro exemplo: Declaração de uma variável
# O que significa cada parte: 1 Nome da variável, 2 operador de atribuição=, 3 valor armazenado

tamanho_fonte = 10

# Modificando o valor da variável criada previamente
tamanho_fonte = 11

# Criando uma segunda variável e atribuindo o valor da que já existe

outra_variavel = tamanho_fonte

# Modificando o valor da variável criada inicialmente não afeta a segunda variável

tamanho_fonte = 14

print(outra_variavel)
print(tamanho_fonte)

# O código abaixo dá erro
#  Pois vamos tentar usar uma variável sem criar ela antes

# tamanho_fonte = novo_tamanho

# novo_tamanho = 20

# erro no console

# File "/home/paulo/aprenda-programar-python/cap04/variaveis.py", line 23, in <module>
#     tamanho_fonte = novo_tamanho
# NameError: name 'novo_tamanho' is not defined

# Variáveis numéricas
# Não usamos ponto para separar centenas, milhar, milhão
# e as casas decimais são separadas por ponto, como nos estados unidos eles fazem

saldo_bancario = 1000 # valor mil
saldo_bancario = 1.000 # valor um, seguido de três zeros

tamanho_fonte = 10.5 # aqui no Brasil seria 10,5

# Percentual não usa o símbolo %
# usamos 0. o valor desejado
zoom = 0.7
bonus = 0.08

# As linhas acima podem ser usadas para representar 70% e 8% de algo respectivamente
# não usamos símbolos monetários ao tratar de valores R$, U$, símbolo de libra ou euro

# variáveis que armazenam palavras / texto

texto_escrito = "Eu vou aprender programar direito"

outro_texto = 'Eu vou aprender Análise de Dados direito'

mais_um_texto = "Podemos usar aspas simples ou duplas para textos"

texto2 = 'Só não pode querer misturar aspas simples e duplas'

text_mult_linhas = """
primeira linha
segunda linha
terceira linha
"""
texto_exemplo = "Este livro é legal"

outro_exemplo = texto_exemplo

numero_um = '1'
numero_dois = "2"
numero_tres = "3"

primeiro_nome = "Paulo"
segundo_nome = "Nascimento"

nome_completo = primeiro_nome + segundo_nome

saudacao = "Olá " + primeiro_nome


# tentar juntar numero com string dá erro
# código feito abaixo de propósito para dar erro

# numero = 10
# letra = 'a'
# resultado = numero + letra
# TypeError: unsupported operand type(s) for +: 'int' and 'str'

# obs: javascript poderia fazer direto 'a' + 10
# ou guardar numa variável
# js faz type coercion, que converte o tipo number pra string e concatena
# ficaria a10 no console, eu fiz o teste


# tem que tomar cuidado ao abrir aspas, para fechar também
# texto = "Dá erro pois tem uma asoas sem fechar""
# SyntaxError: unterminated string literal (detected at line 90)

# o jeito certo de mostrar aspas no texto é como a seguir
# começando o texto com aspas simples e usando aspas duplas no meio
texto_aspas = 'Assim se exibe "aspas duplas" num texto em python '
# print(texto_aspas)

# ou com barra, caracter de escape

texto_aspas2 = "Pode usar caracter de escape \" pra exibir aspas duplas com a string entre aspas duplas"
# print(texto_aspas2)


# Variáveis do tipo booleanas

usuario_conectado = True 

lampada_acesa = False 


# Tipos de dados
# no livro, veremos os seguintes tipos
# números inteiros, decimais, textos e booleanos
# mas existem outros

# certas operações só podem ser realizadas com variáveis de determinados tipos
# exemplo: operações matemáticas, somente com números
# tornar maiúscula ou minúscula, somente letras

numero_int = 2

numero_str = '2'

# operações matemáticas

qtd_balas = 20 - 1

# operações matemáticas com números
soma = 3 + 5
subtracao = 5 - 3
multiplicacao = 4 * 4
divisão = 8 / 2

# operações matemáticas com variáveis
qtd_balas = 20
nova_qtd_balas = qtd_balas - 1

# melhorando o código acima (reduzindo variável)
qtd_balas = 20
qtd_balas = qtd_balas - 1

# pequeno desafio
# pensar no valor de x e y após rodar o código

x = 2
y = 2

x = y + 2 
y = x + 2

print(x) # 4
print(y) # 6
# acertei :D

# ordem dos operadores é igual na matemática
# multiplicaçao ou divisão, soma ou subtração

# supondo que queira calcular a média
# a linha abaixo não serve pra média
total_disparos_partida_um = 1000
total_disparos_partida_dois = 500
media = total_disparos_partida_um + total_disparos_partida_dois / 2 # errado
media = (total_disparos_partida_um + total_disparos_partida_dois) / 2 # correto
# para alterar a ordem tem que usar parênteses

# operador composto
qtd_balas = 20
qtd_balas -= 1 
# reduz um sem usar uma nova variável

balas_subtraidas = 3
qtd_balas = 20
qtd_balas -= balas_subtraidas

# podemos usar com outras operações
# +=, -=, *=, /=

# operador módulo: resto da divisão %
# não é o único uso, mas muito popular
# verificar se um número é par ou ímpar
# com base no resto da divisão por 2
# se for zero, é par, se for 1, é impar

resto_divisao = 2 % 2 # 0

# erros comuns
# Esquecer das aspas ao declarar string;
# Código errado
# saudacao = “Olá mundo
# Código certo
saudacao = "Olá mundo"


# Utilizar variável sem declarar antes
# Código errado
# saudacao = nova_saudacao

# Código certo
nova_saudacao =  "Olá mundo no Python"
saudacao = nova_saudacao

# Declarar variável com dois sinais de igual
# Código errado
# saudacao == "Olá mundo"

# código certo
saudacao = "Olá mundo"

# Escrita incorreta de variáveis booleanas – esse já cometi em python rs
# Código errado
# variavel_booleana = true
# outra_variavel_booleana = "True"


# Código certo
variavel_booleana = True
outra_variavel_booleana = True

# Usar vírgula para separar casas decimais. Em python o correto é ponto, padrão americano
# Código errado
# salario = 100,5

# código certo
salario = 100.5


# parei na pag 68 do pdf