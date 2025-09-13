M = 0
Q = 0
D = 0
C = 0
CIN = 0
V = 0

x = int(input('Cantidad a retirar: '))

if x >= 20:
    while x >= 1000:
        M += 1
        x -= 1000
    while x >= 500:
        Q += 1
        x -= 500
    while x >= 200:
        D += 1
        x -= 200
    while x >= 100:
        C += 1
        x -= 100
    while x >= 50:
        CIN += 1
        x -= 50
    while x >= 20:
        V += 1
        x -= 20
if x == 0:
    print(f'{M} billetes de 1000, {Q} billetes de 500, {D} billetes de 200, {C} billetes de 100, {CIN} billetes de 50 y {V} billetes de 20')
else:
    print("no es un multiplo de 20, cerrando sesion")