# nome = "Paulo
# SyntaxError: unterminated string literal (detected at line 1)

# 2 = x
# SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?

# x == 2
# NameError: name 'x' is not defined

# nome = 'Paulo, idade: ' + 35
# TypeError: can only concatenate str (not "int") to str

# x = 2
# y = "2"
# resultado = x + y

# Traceback (most recent call last):
#   File "/home/paulo/aprenda-programar-python/cap05/erros.py", line 15, in <module>
#     resultado = x + y
# TypeError: unsupported operand type(s) for +: 'int' and 'str'

# metros = 1

# # lógica errada,
# centimetros = metros / 100
# # lógica certa
# centimetros = metros * 100

valor = 1000.0
percentual = 0.1
resposta = valor * percentual
print(resposta)

# Traceback (most recent call last):
#   File "/home/paulo/aprenda-programar-python/cap05/erros.py", line 31, in <module>
#     resposta = valor * percentual
# TypeError: can't multiply sequence by non-int of type 'float'