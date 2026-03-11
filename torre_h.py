import time

def medir_tiempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"[{func.__name__}] Tiempo de ejecución: {fin - inicio:.8f} segundos")
        return resultado
    return wrapper

def moveDisks(n, src, helper, dst):
    if n > 0:
        moveDisks(n-1, src, dst, helper)
        print('Moviendo disco #{} de {} a {}'.format(n, src, dst))
        moveDisks(n-1, helper, src, dst)

@medir_tiempo
def ejecutar_hanoi(n):
    print(f"=== Iniciando Torres de Hanói con {n} discos ===")
    moveDisks(n, 'Origen', 'Auxiliar', 'Destino')
    print("=== Terminado ===")

discos = int(input("Ingresa el número de discos: "))
ejecutar_hanoi(discos)