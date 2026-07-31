# Exercicio do maior

a = float(input("Valor A: "))
b = float(input("Valor B: "))
c = float(input("Valor C: "))

def maior_valor(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(f"Maior: {resultado}")

#Perimetro triangulo

a = float(input("Lado A: "))
b = float(input("Lado B: "))
c = float(input("Lado C: "))

soma = a + b + c

print(f"Maior: {soma}")

#Nota

a = float(input("Valor A: "))

def nota(a):
    if a > 10 or a < 0:
        return "Nota inválida"
    elif a >= 9:
        return "A"
    elif a >= 8:
        return "B"
    elif a >= 7:
        return "C"
    elif a >= 6:
        return "D"
    else:
        return "F"

print(f"Nota: {nota(a)}")

# Aluno passar (inacabado)

a = float(input("Aulas: "))
b= float(input("Faltas: "))
c = float(input("Nota: "))


def maior_valor(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c