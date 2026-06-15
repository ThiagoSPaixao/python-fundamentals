
# ==========================
# Variáveis
# ==========================

# Desafio 1

# Crie variáveis para armazenar:

# Seu nome
# Sua idade
# Sua altura
# Se você está estudando Python

nome = "Thiago"
idade = 35
altura = 1.72
estudando_python = True

print (nome, idade, altura, "Estudando Python?", estudando_python)

# ==========================
# Verificando tipos
# ==========================

# Desafio 2 - Descubra o tipo de cada variável usando "type"

print (type(nome))
print (type(idade))
print (type(altura))
print (type(estudando_python))

# ==========================
# Exemplo de concatenação + variáveis
# ==========================
# Desafio 3 - Crie uma variável para cada tipo estudado

veiculo = "moto"
marca = "honda"
modelo = "CG Start 160"
ano = 2018
valor = 11200.89
venda = (
    veiculo + " "
    + marca + " "
    + modelo + " "
    + str(ano) + " "
    + str(valor)
)

print (venda)

# ==========================
# Operações matemáticas
# ==========================

# Desafio 4 - Faça algumas operações matemáticas:

numero1 = 10
numero2 = 5

print(numero1 + numero2)
print(numero1 - numero2)
print(numero1 * numero2)
print(numero1 / numero2)