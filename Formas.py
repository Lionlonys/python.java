import math

def pode_ser_triangula(a, b, c):
    "verifica se tres lados podem formar um triangulo"
    return a + b > c and a + c > b and c + b> a
def tipo_triangulo(a, b, c,):
    if a == b == c: 
        return "Equiátero" 
    elif a == b or a == c or b == c:
        return "isosceles"
    else:
     return "escaleno"
    

a = float(input("digite o priemeiro lado do triangulo "))
b = float(input("digite o segundo lado do triango "))
c = float(input("digite o terceiro lado do triangulo "))
          
if pode_ser_triangula(a, b, c): 
    print(f"os lados {a} {b} {c} formam um triangulo {tipo_triangulo(a, b, c)}")
else:
    print('nao é tri')