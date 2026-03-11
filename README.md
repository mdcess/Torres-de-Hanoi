# Torres-de-Hanoi
El código se compila y ejecuta con python3 torre_h.py, al estar en el dir /Torres-de-Hanoi


# Función medir_tiempo
Implementé esta función ya que nos mide el tiempo de ejecución en segundos del programa

# Función moveDisks()
Define cuantos discos hay, el poste de origen, el auxiliar y el destino, ocupamos de manera recursiva moveDisks para los n-1 discos que queden (1 es el disco más grande que ya está en el poste destino).

# Función ejecutar_hanoi()
Llama a la función moveDisks pero aquí le pone nombres de texto reales a los postes, en vez de src, helper y dst para que el usuario los lea.

Complejidad de tiempo:
O(2^n) ya que la función debe realizar dos llamadas recursivas para n-1 discos, además de un movimiento constante y esto resulta en 2^n - 1 movimientos. De la misma forma que fibonacci crece de forma exponencial.

Complejidad de espacio:
O(n) de la misma manera que Fibonacci, el espacio está determinado por la profundidad de la pila de llamadas del sistema.