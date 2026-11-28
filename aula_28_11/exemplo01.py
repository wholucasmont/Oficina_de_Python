def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

x = int(input("Digite um numero: "))
y = int(input("Digite outro numero: "))

print(f"A soma: {somar(x, y)}")
print(f"A subtração: {subtrair(x, y)}")
print(f"A multipliciação: {multiplicar(x, y)}")
print(f"A divisão: {dividir(x, y)}")