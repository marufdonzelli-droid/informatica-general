def Prom (a, b, c):
    mayor = max(a, b, c)
    menor = min(a, b, c)
    medio = a + b + c - menor - mayor
    promedio = (menor + mayor)/2
    return promedio

def main ():
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))
    c = int(input("Ingrese el tercer número: "))
    promedio = Prom (a, b, c)
    if promedio == medio:
        return True
        else:
            return False
    while True:
        try:
            print("Están igualmente distanciados!")
            break
        except ValueError:
            print("NO Están igualmente distanciados!")
main()
