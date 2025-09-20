def suma_recursiva(lista_de_numeros):
  if len(lista_de_numeros) == 0:
    return 0
  else:
    primer_elemento = lista_de_numeros[0]
    resto_de_la_lista = lista_de_numeros[1:]
    return primer_elemento + suma_recursiva(resto_de_la_lista)
mi_lista = [5, 10, 15]
resultado_suma = suma_recursiva(mi_lista)
print(f"La suma de la lista es: {resultado_suma}")

def contar_digitos(numero):
  if numero < 0:
    numero = -numero
  if numero < 10:
    return 1
  else:
    return 1 + contar_digitos(numero//10)
numero_test = 98765
print(f"El número {numero_test} tiene {contar_digitos(numero_test)} dígitos.")

def eliminar_recursivo(pila, k):
    if k == 0:
        pila.pop()
        return
    elemento_superior = pila.pop()
    eliminar_recursivo(pila, k - 1)
    pila.append(elemento_superior)
def eliminar_elemento_medio(pila):
    indice_medio = len(pila) // 2
    eliminar_recursivo(pila, indice_medio)

mi_pila = [1, 2, 3, 4, 5]
print(f"Pila original: {mi_pila}")
eliminar_elemento_medio(mi_pila)
print(f"Pila modificada: {mi_pila}")

mi_pila_par = [10, 20, 30, 40]
print(f"Pila original: {mi_pila_par}")
eliminar_elemento_medio(mi_pila_par)
print(f"Pila modificada: {mi_pila_par}")

def es_palindromo(cadena):
  if len(cadena) <= 1:
    return True
  else:
    if cadena[0] == cadena[-1]:
      subcadena = cadena[1:-1]
      return es_palindromo(subcadena)
    else:
      return False

print(f"'ana' es palíndromo? {es_palindromo('ana')}")
print(f"'casa' es palíndromo? {es_palindromo('casa')}")
print(f"'reconocer' es palíndromo? {es_palindromo('reconocer')}")