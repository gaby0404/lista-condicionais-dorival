"""
#Exercicio 1
import math

h0 = float(input("Digite a altura inicial: "))

if h0 < 0:
    print("Altura inválida: a altura não pode ser negativa")
else:
    g = -9.8
    t = math.sqrt((2 * h0) / -g)
    print(f"Tempo para atingir o solo: {t:.2f} segundos")
"""

"""
#Exercício 2
lado1 = float(input("Digite o valor correspondente ao lado 1: "))
lado2 = float(input("Digite o valor correspondente ao lado 2: "))
lado3 = float(input("Digite o valor correspondente ao lado 3: "))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):

    if lado1 == lado2 == lado3:
        print("É equilátero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("É isósceles")
    else:
        print("É escaleno")

    maior = max(lado1, lado2, lado3)

    if maior == lado1:
        retangulo = (lado2**2 + lado3**2 == lado1**2)
    elif maior == lado2:
        retangulo = (lado1**2 + lado3**2 == lado2**2)
    else:
        retangulo = (lado1**2 + lado2**2 == lado3**2)

    if retangulo:
        print("Também é retângulo")

else:
    print("Triângulo inválido")
"""

"""
#Exercício 3
ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print("Ano bissexto")
else:
    print("Não é bissexto")
"""

"""
#Exercício 4
salario = float(input("Digite o salário bruto: "))

imposto = 0

if salario <= 2000:
    imposto = 0

elif salario <= 4000:
    imposto = (salario - 2000) * 0.10

elif salario <= 8000:
    imposto = (2000 * 0.10) + (salario - 4000) * 0.20

else:
    imposto = (2000 * 0.10) + (4000 * 0.20) + (salario - 8000) * 0.30

salario_liquido = salario - imposto

print(f"Salário bruto: R$ {salario:.2f}")
print(f"Imposto: R$ {imposto:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")
"""

"""
#Exercício 5
velocidade = float(input("Velocidade do carro (km/h): "))
limite = float(input("Limite da via (km/h): "))
if limite <= 100:
    tolerancia = 7
else:
    tolerancia = limite * 0.07

maximo_permitido = limite + tolerancia

if velocidade <= maximo_permitido:
    print("Isento")
else:
    excesso = velocidade - maximo_permitido
    percentual = (excesso / maximo_permitido) * 100

    if percentual <= 20:
        print("Multa Média")
    elif percentual <= 50:
        print("Multa Grave")
    else:
        print("Multa Gravíssima + Suspensão")
"""

"""
#Exercício 6
dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano: "))
ano_atual = 2026
if ano < 1900 or ano > ano_atual:
    print("Data inválida")
else:
    if mes < 1 or mes > 12:
        print("Data inválida")
    else:
        bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
        if mes == 2:
            if bissexto:
                max_dia = 29
            else:
                max_dia = 28
        elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
            max_dia = 30
        else:
            max_dia = 31
        if dia < 1 or dia > max_dia:
            print("Data inválida")
        else:
            print("Data válida")
"""

"""
#Exercício 7
import math
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))
if a == 0:
    print("Não é uma equação de segundo grau")
else:
    delta = b**2 - 4*a*c
    print("Delta =", delta)

    if delta < 0:
        print("A equação não possui raízes reais")
    elif delta == 0:
        x = -b / (2*a)
        print("Raiz única:", x)
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print("Duas raízes:", x1, "e", x2)
"""

"""
#Exercício 8
valor = int(input("Valor do saque: R$ "))
if valor == 1 or valor == 3 or valor < 0:
    print("Valor impossível de sacar com as notas disponíveis")
else:
    n100 = valor // 100
    valor = valor % 100

    n50 = valor // 50
    valor = valor % 50

    n20 = valor // 20
    valor = valor % 20

    n10 = valor // 10
    valor = valor % 10

    n5 = valor // 5
    valor = valor % 5

    n2 = valor // 2
    valor = valor % 2

    if valor != 0:
        print("Valor impossível de sacar com as notas disponíveis")
    else:
        # 4. Exibe apenas as notas que serão entregues
        if n100 > 0: print(f"{n100} nota(s) de R$ 100")
        if n50 > 0:  print(f"{n50} nota(s) de R$ 50")
        if n20 > 0:  print(f"{n20} nota(s) de R$ 20")
        if n10 > 0:  print(f"{n10} nota(s) de R$ 10")
        if n5 > 0:   print(f"{n5} nota(s) de R$ 5")
        if n2 > 0:   print(f"{n2} nota(s) de R$ 2")
"""

"""
#Exercício 9
hi = int(input("Hora inicial: "))
mi = int(input("Minuto inicial: "))
hf = int(input("Hora final: "))
mf = int(input("Minuto final: "))
inicio = hi * 60 + mi
fim = hf * 60 + mf
if fim <= inicio:
    fim += 24 * 60
duracao = fim - inicio
horas = duracao // 60
minutos = duracao % 60
print(f"O jogo durou {horas} hora(s) e {minutos} minuto(s)")
"""

"""
#Exercício 10
senha = input("Digite a senha: ")
if len(senha) < 8:
    print("Inválida")
elif senha.isalpha() or senha.isdigit():
    print("Fraca")
elif senha.isalnum():
    print("Média")
else:
    print("Forte")
"""

"""
#Exercício 11
x1 = float(input("x1 (superior esquerdo): "))
y1 = float(input("y1 (superior esquerdo): "))
x2 = float(input("x2 (inferior direito): "))
y2 = float(input("y2 (inferior direito): "))

x3 = float(input("x3 (superior esquerdo): "))
y3 = float(input("y3 (superior esquerdo): "))
x4 = float(input("x4 (inferior direito): "))
y4 = float(input("y4 (inferior direito): "))
if x2 < x3 or x4 < x1 or y2 > y3 or y4 > y1:
    print("Não se sobrepõem")
else:
    print("Se sobrepõem")
"""

"""
#Exercício 12
li = int(input("Linha inicial: "))
ci = int(input("Coluna inicial: "))

lf = int(input("Linha final: "))
cf = int(input("Coluna final: "))
if li < 1 or li > 8 or ci < 1 or ci > 8 or lf < 1 or lf > 8 or cf < 1 or cf > 8:
    print("Posição inválida")
else:
    dl = abs(li - lf)
    dc = abs(ci - cf)
    if (dl == 2 and dc == 1) or (dl == 1 and dc == 2):
        print("Movimento válido")
    else:
        print("Movimento inválido")
"""

"""
#Exercício 13
import math
xc = float(input("Digite a coordenada x do centro (xc): "))
yc = float(input("Digite a coordenada y do centro (yc): "))
r  = float(input("Digite o raio do círculo (r): "))

x = float(input("Digite a coordenada x do ponto P: "))
y = float(input("Digite a coordenada y do ponto P: "))
distancia = math.sqrt((x - xc)**2 + (y - yc)**2)
if distancia < r:
    print("O ponto está: Dentro")
elif distancia == r:
    print("O ponto está: Na Borda")
else:
    print("O ponto está: Fora")
"""

"""
#Exercício 14
numero = int(input("Digite um número inteiro de 5 dígitos: "))
if numero < 10000 or numero > 99999:
    print("Erro: O número deve ter exatamente 5 dígitos.")
else:
    d1 = numero // 10000
    d2 = (numero // 1000) % 10

    d4 = (numero // 10) % 10
    d5 = numero % 10
    if d1 == d5 and d2 == d4:
        print(f"O número {numero} é um palíndromo!")
    else:
        print(f"O número {numero} não é um palíndromo.")
"""

"""
#Exercício 15
peso = float(input("Digite o peso da carga (em kg): "))
regiao = input("Digite a região (Sudeste, Sul, Norte/Nordeste, Centro-Oeste): ").strip().lower()
premium = input("O usuário é assinante Premium? (Sim/Não): ").strip().lower() == "sim"
valor_base = 0
if regiao == "sudeste":
    valor_base = 10 + (peso * 2)
elif regiao == "sul":
    valor_base = 15 + (peso * 3)
elif regiao in ["norte", "nordeste", "norte/nordeste"]:
    valor_base = 25 + (peso * 5)
elif regiao == "centro-oeste":
    valor_base = 20 + (peso * 4)
else:
    print("Região inválida!")
    valor_base = None
if valor_base is not None:
    if peso > 20:
        valor_base += 30
    if premium:
        valor_base *= 0.80
    print(f"\nO valor final do frete é: R$ {valor_base:.2f}")
"""