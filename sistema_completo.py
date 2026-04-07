import random
import psutil
import time
from datetime import datetime
import os

# ========================
# FUNÇÕES BÁSICAS
# ========================

def saudacao():
    nome = input("Nome: ")
    print("Olá,", nome)

def soma():
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))
    print("Soma:", a + b)

def media_notas():
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    print("Média:", (n1+n2+n3)/3)

def par_impar():
    num = int(input("Número: "))
    print("Par" if num % 2 == 0 else "Ímpar")

def tabuada():
    num = int(input("Número: "))
    limite = int(input("Até: "))
    for i in range(1, limite+1):
        print(f"{num} x {i} = {num*i}")

def vogais():
    frase = input("Frase: ").lower()
    cont = sum(1 for l in frase if l in "aeiou")
    print("Vogais:", cont)

def lista_numeros():
    n = int(input("Quantidade: "))
    lista = [float(input("Número: ")) for _ in range(n)]
    print("Maior:", max(lista))
    print("Menor:", min(lista))
    print("Média:", sum(lista)/len(lista))

# ========================
# JOGO
# ========================

def jogo():
    numero = random.randint(1,100)
    tentativas = 0

    while True:
        chute = int(input("Adivinhe: "))
        tentativas += 1

        if chute == numero:
            print("Acertou em", tentativas)
            break
        elif chute < numero:
            print("Maior")
        else:
            print("Menor")

# ========================
# CALCULADORA
# ========================

def calculadora():
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))

    print("1-Somar 2-Subtrair 3-Multiplicar 4-Dividir")
    op = input("Escolha: ")

    if op == "1":
        print(a+b)
    elif op == "2":
        print(a-b)
    elif op == "3":
        print(a*b)
    elif op == "4":
        print("Erro" if b == 0 else a/b)

# ========================
# ARQUIVO TXT
# ========================

def tarefas():
    while True:
        print("\n1-Adicionar\n2-Listar\n3-Voltar")
        op = input("Escolha: ")

        if op == "1":
            tarefa = input("Tarefa: ")
            with open("tarefas.txt","a") as f:
                f.write(tarefa+"\n")

        elif op == "2":
            try:
                with open("tarefas.txt","r") as f:
                    for i, linha in enumerate(f,1):
                        print(i,"-",linha.strip())
            except:
                print("Nenhuma tarefa ainda")

        else:
            break

# ========================
# SISTEMA (MONITOR)
# ========================

def monitor_ram():
    while True:
        os.system("cls")
        mem = psutil.virtual_memory()
        print(f"RAM Total: {mem.total/1024**2:.2f} MB")
        print(f"Uso: {mem.percent}%")
        print(f"Livre: {mem.available/1024**2:.2f} MB")
        time.sleep(2)

def monitor_cpu():
    while True:
        os.system("cls")
        print("CPU Total:", psutil.cpu_percent())
        print("Por núcleo:", psutil.cpu_percent(percpu=True))
        time.sleep(2)

def monitor_rede():
    old = psutil.net_io_counters()
    while True:
        os.system("cls")
        time.sleep(1)
        new = psutil.net_io_counters()

        down = (new.bytes_recv - old.bytes_recv)/1024
        up = (new.bytes_sent - old.bytes_sent)/1024

        print(f"Download: {down:.2f} KB/s")
        print(f"Upload: {up:.2f} KB/s")

        old = new

def monitor_disco():
    os.system("cls")
    for p in psutil.disk_partitions():
        uso = psutil.disk_usage(p.mountpoint)
        print(p.mountpoint, "-", uso.percent, "% usado")

# ========================
# MENU PRINCIPAL
# ========================

while True:
    print("\n===== SISTEMA COMPLETO =====")
    print("1-Saudação")
    print("2-Soma")
    print("3-Média")
    print("4-Par ou Ímpar")
    print("5-Tabuada")
    print("6-Vogais")
    print("7-Lista números")
    print("8-Jogo")
    print("9-Calculadora")
    print("10-Tarefas TXT")
    print("11-Monitor RAM")
    print("12-Monitor CPU")
    print("13-Monitor Rede")
    print("14-Monitor Disco")
    print("0-Sair")

    op = input("Escolha: ")

    if op == "1": saudacao()
    elif op == "2": soma()
    elif op == "3": media_notas()
    elif op == "4": par_impar()
    elif op == "5": tabuada()
    elif op == "6": vogais()
    elif op == "7": lista_numeros()
    elif op == "8": jogo()
    elif op == "9": calculadora()
    elif op == "10": tarefas()
    elif op == "11": monitor_ram()
    elif op == "12": monitor_cpu()
    elif op == "13": monitor_rede()
    elif op == "14": monitor_disco()
    elif op == "0":
        print("Saindo...")
        break