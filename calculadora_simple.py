'''
calculadora_silple.py
Author: Adeel
Description: Calculadora basica en Python
Fecha: 28/10/2025
'''

def sumar(a,b):
    return(a + b)
def restar(a,b):
    return a - b
def multi(a,b):
    return a * b
def dividar(a,b):
    if b == 0:
        return "Error: division entre cero"
    else:
        a/b
def main():
    print("Calculdora simple")
    x = float(input("Entre el primer numero: "))
    y = float(input("Entre el segundo numero: "))
    
    print(f'sumar {sumar(x,y)}')
    print(f'resta {restar(x,y)}')
    print(f'multi{multi(x,y)}')
    print(f'dividar{dividar(x,y)}')
    
    main(x,y)
    