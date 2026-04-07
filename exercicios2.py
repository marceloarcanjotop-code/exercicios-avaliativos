print("===== EXERCÍCIOS COM REPETIÇÃO =====\n")

# 1 - Soma das idades (30 alunos)
soma = 0
for i in range(30):
    idade = int(input(f"Idade aluno {i+1}: "))
    soma += idade
print("Soma das idades:", soma)

# 2 - Média das idades (50 alunos)
soma = 0
for i in range(50):
    idade = int(input(f"Idade aluno {i+1}: "))
    soma += idade
print("Média das idades:", soma / 50)

# 3 - Quantos alunos têm 30 anos (100 alunos)
cont = 0
for i in range(100):
    idade = int(input(f"Idade aluno {i+1}: "))
    if idade == 30:
        cont += 1
print("Quantidade com 30 anos:", cont)

# 4 - Soma notas >= 5 (turma qualquer)
n = int(input("\nQuantidade de alunos: "))
soma = 0
for i in range(n):
    nota = float(input(f"Nota aluno {i+1}: "))
    if nota >= 5:
        soma += nota
print("Soma notas >= 5:", soma)

# 5 - Soma de todas as notas
soma = 0
for i in range(n):
    nota = float(input(f"Nota aluno {i+1}: "))
    soma += nota
print("Soma total:", soma)

# 6 - Média das notas
print("Média:", soma / n)

# 7 - (repetido) soma notas >= 5
soma = 0
for i in range(n):
    nota = float(input(f"Nota aluno {i+1}: "))
    if nota >= 5:
        soma += nota
print("Soma notas >= 5:", soma)

# 8 - Soma idades > 25
soma = 0
for i in range(n):
    idade = int(input(f"Idade aluno {i+1}: "))
    if idade > 25:
        soma += idade
print("Soma idades > 25:", soma)

# 9 - Quantos têm 30 anos
cont = 0
for i in range(n):
    idade = int(input(f"Idade aluno {i+1}: "))
    if idade == 30:
        cont += 1
print("Quantidade com 30 anos:", cont)

# 10 - Média idades entre 25 e 40
soma = 0
cont = 0
for i in range(n):
    idade = int(input(f"Idade aluno {i+1}: "))
    if 25 < idade < 40:
        soma += idade
        cont += 1
if cont > 0:
    print("Média:", soma / cont)
else:
    print("Nenhum aluno nessa faixa")

# 11 - Média notas entre 5 e 7
soma = 0
cont = 0
for i in range(n):
    nota = float(input(f"Nota aluno {i+1}: "))
    if 5 < nota < 7:
        soma += nota
        cont += 1
if cont > 0:
    print("Média:", soma / cont)
else:
    print("Nenhum aluno nessa faixa")

# 12 - Fatorial
num = int(input("\nDigite um número: "))
fat = 1
for i in range(1, num+1):
    fat *= i
print("Fatorial:", fat)

# 13 - Número primo
num = int(input("\nDigite um número: "))
primo = True

if num < 2:
    primo = False
else:
    for i in range(2, num):
        if num % i == 0:
            primo = False
            break

if primo:
    print("É primo")
else:
    print("Não é primo")