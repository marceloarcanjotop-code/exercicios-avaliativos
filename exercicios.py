import math

print("===== EXERCÍCIOS =====\n")

# 1
f1 = int(input("Faltas 1º bimestre: "))
f2 = int(input("Faltas 2º bimestre: "))
print("Soma das faltas:", f1 + f2)

# 2
n1 = float(input("\nNota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
print("Soma das notas:", n1 + n2 + n3)

# 3
media = (n1 + n2 + n3) / 3
print("Média:", media)

# 4
horas = int(input("\nHoras: "))
minutos = int(input("Minutos: "))
total_min = horas * 60 + minutos
print("Total em minutos:", total_min)

# 5
c = float(input("\nTemperatura em Celsius: "))
f = 32 + 1.8 * c
print("Fahrenheit:", f)

# 6
a = float(input("\nLado 1: "))
b = float(input("Lado 2: "))
hip = math.sqrt(a**2 + b**2)
print("Hipotenusa:", hip)

# 7
A = int(input("\nA: "))
B = int(input("B: "))
C = int(input("C: "))
D = int(input("D: "))
media1 = (A*3 + B*4 + C*2 + D*5) / 14
print("Média 1:", media1)

# 8
media2 = (A*7 + B*3 + C*4 + D*2) / 16
print("Média 2:", media2)

# 9
prestacao = float(input("\nPrestação atual: "))
taxa = float(input("Taxa (%): "))
dias = int(input("Dias de atraso: "))
nova = prestacao + prestacao * (taxa/100) * dias
print("Nova prestação:", nova)

# 10
raio = float(input("\nRaio do cilindro: "))
altura = float(input("Altura do cilindro: "))
volume_cil = 3.14 * (raio**2) * altura
print("Volume do cilindro:", volume_cil)

# 11
volume_cone = (3.14 * (raio**2) * altura) / 3
print("Volume do cone:", volume_cone)

# 12
area_base = 3.14 * (raio**2)
area_lateral = 2 * 3.14 * raio * altura
area_total = 2 * area_base + area_lateral
print("Área do cilindro:", area_total)