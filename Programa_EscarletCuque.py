from graphviz import Digraph
import os

# (por si acaso no reconoce Graphviz)
os.environ["PATH"] += os.pathsep + r"C:\Program Files\Graphviz\bin"

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

def es_operador(c):
    return c in ['+', '-', '*', '/']

def infija_a_postfija(expresion):
    precedencia = {'+':1, '-':1, '*':2, '/':2}
    salida = []
    pila = []

    tokens = expresion.split()

    for token in tokens:
        if token.isdigit():
            salida.append(token)
        elif token == '(':
            pila.append(token)
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()
        else:
            while (pila and pila[-1] != '(' and 
                   precedencia[token] <= precedencia[pila[-1]]):
                salida.append(pila.pop())
            pila.append(token)

    while pila:
        salida.append(pila.pop())

    return salida

def construir_arbol(postfija):
    pila = []

    for token in postfija:
        nodo = Nodo(token)

        if not es_operador(token):
            pila.append(nodo)
        else:
            nodo.der = pila.pop()
            nodo.izq = pila.pop()
            pila.append(nodo)

    return pila[0]

def dibujar_arbol(nodo):
    dot = Digraph()

    def recorrer(n):
        if n:
            dot.node(str(id(n)), n.valor)
            if n.izq:
                dot.edge(str(id(n)), str(id(n.izq)))
                recorrer(n.izq)
            if n.der:
                dot.edge(str(id(n)), str(id(n.der)))
                recorrer(n.der)

    recorrer(nodo)
    return dot

expresion = input("Ingresa la expresión (usa espacios, ejemplo: 3 * ( 9 - 3 * 4 )): ")

# Validación básica
if not expresion:
    print("No ingresaste nada.")
else:
    postfija = infija_a_postfija(expresion)
    arbol = construir_arbol(postfija)
    grafico = dibujar_arbol(arbol)

    grafico.render("arbol_expresion", view=True)