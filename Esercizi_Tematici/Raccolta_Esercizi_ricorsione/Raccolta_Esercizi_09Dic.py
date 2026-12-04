# Tenere tree.py e nary_tree.py nella stessa cartella.
# Preparazione alla simulazione del 9 dicembre 2026 - Canale MZ
# Completare le funzioni senza modificarne la firma.
# Gli esercizi di ricorsione richiedono una soluzione ricorsiva (anche ausiliaria).
# Gli esercizi sulle matrici non richiedono ricorsione.
# I cicli sono ammessi salvo dove esplicitamente vietati.
# Eseguire questo file per confrontare risultati e valori attesi.

# PARTE 1 - RICORSIONE (LEZIONI 16 E 17)

'''
ESERCIZI SVOLTI SU LABORATORIO 7. CERCARE LI PER LE SOLUZIONI(1-8).
'''

# ESERCIZIO 1
# Si definisca una funzione ricorsiva che riceve un intero non negativo n e
# restituisce la somma delle sue cifre dispari. Se non ci sono cifre dispari
# restituisce 0. Non usare cicli né convertire n in stringa. Esempio: 52731
# -> 16.
def somma_cifre_dispari(n: int) -> int:
    #svolto già in Laboratorio 7
    pass

# ESERCIZIO 2
# Si definisca una funzione ricorsiva che restituisce una nuova stringa
# contenente i caratteri di s in ordine inverso. Non usare cicli, reversed()
# o slicing con passo negativo. Esempio: 'casa' -> 'asac'.
def inverti(s: str) -> str:
     #svolto già in Laboratorio 7
    pass

# ESERCIZIO 3
# Date due liste di interi ordinate in ordine crescente, restituire una
# nuova lista ordinata contenente tutti gli elementi di entrambe,
# conservando i duplicati. Non modificare gli input. Non usare sort/sorted
# né cicli. Adattamento ricorsivo di esercizi13.py: non è richiesto un costo
# lineare delle copie delle liste. Esempio: [2,4,6], [1,3,3,5,6,7,8] ->
# [1,2,3,3,4,5,6,6,7,8].
def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
     #svolto già in Laboratorio 7
    pass

# ESERCIZIO 4
# Data una lista contenente interi e sottoliste annidate a profondità
# arbitraria, restituire una lista semplice con tutti gli interi
# strettamente positivi, nell'ordine in cui si incontrano da sinistra a
# destra. Conservare i duplicati. Non modificare L. Esempio:
# [2,[-3,4],[0,[2]]] -> [2,4,2].
def estrai_positivi(L: list) -> list[int]:
    pass

# ESERCIZIO 5
# Dato un alfabeto di caratteri distinti e un intero non negativo k,
# restituire l'insieme delle stringhe di lunghezza esattamente k in cui due
# caratteri adiacenti non sono mai uguali. Sono ammesse ripetizioni non
# consecutive. Per k=0 restituire {""}. Non usare itertools. Esempio:
# ['a','b'], 3 -> {'aba','bab'}.
def genera_alternate(alfabeto: list[str], k: int) -> set[str]:
    pass

# ESERCIZIO 6
# Data una lista di interi e sottoliste annidate, restituire un dizionario
# che associa a ogni intero il numero delle sue occorrenze a qualsiasi
# profondità. Non modificare L. Esempio: [2,[2,3],[-1,[3]]] ->
# {2:2,3:2,-1:1}.
def frequenze_annidate(L: list) -> dict[int, int]:
    pass

def check_test(funzione, atteso, *argomenti):
    try:
        risultato = funzione(*argomenti)
        print(funzione.__name__, repr(argomenti), 'OK' if risultato == atteso else 'NON OK', 'ottenuto:', repr(risultato), 'atteso:', repr(atteso))
        return risultato == atteso
    except Exception as errore:
        print(funzione.__name__, 'ERRORE:', errore)
        return False



# ================================================================
# PARTE 2 - ALBERI N-ARI (dopo la spiegazione degli alberi)
# Esercizi 7-9 adattati da De Sensi, esercizi12.py.
# Esercizi 10-12 di consolidamento.
# La classe NaryTree e fornita: non modificarla.
# Tutti gli alberi sono finiti, non vuoti e senza nodi condivisi.
# Ogni esercizio richiede una soluzione ricorsiva.
# ================================================================
from nary_tree import NaryTree

# ESERCIZIO 7
# Si definisca una funzione ricorsiva che restituisce il numero di nodi
# dell'albero, inclusa la radice. Non modificare l'albero.
def conta_nodi(nodo: NaryTree) -> int:
    if nodo is None:
        return 0
    conta = 1
    for elemento in nodo.sons:
        conta += conta_nodi(elemento)
    return conta

# ESERCIZIO 8
# Restituire il numero di nodi privi di figli. Un albero con un solo
# nodo ha una foglia. Non modificare l'albero.
def conta_foglie(nodo: NaryTree) -> int:
    if nodo is None:
        return 0
    if not nodo.sons:
        return 1
    conta = 0
    for elemento in nodo.sons:
        conta += conta_foglie(elemento)
    return conta
# ESERCIZIO 9
# Dato un albero con valori stringa, restituire la concatenazione dei
# valori visitando prima la radice e poi i sottoalberi da sinistra a
# destra. Non aggiungere separatori e non modificare l'albero.
# Esempio: A con figli B (figlio D) e C -> "ABDC".
def concatena_valori(nodo: NaryTree) -> str:
    if nodo is None:
        return ""
    stringa = str(nodo.value)
    if not nodo.sons:
        return stringa
    for elemento in nodo.sons:
        stringa += concatena_valori(elemento)
    return stringa

# ESERCIZIO 10
# Dato un albero di interi e un livello k >= 0, restituire la lista
# dei valori dei nodi esattamente a quel livello, da sinistra a destra.
# La radice ha livello 0. Conservare i duplicati. Se il livello non
# esiste, restituire []. Non modificare l'albero.
def valori_al_livello(nodo: NaryTree, k: int) -> list[int]:
    risultato = []
    if nodo is None:
        return []
    if k == 0:
        return [nodo.value]
    for elementi in nodo.sons:
        risultato.extend(valori_al_livello(elementi,k-1))
    return risultato

# ESERCIZIO 11
# Modificare direttamente un albero di interi aggiungendo a ciascun
# valore la profondita del nodo (radice a livello 0). Non modificare
# la struttura. La funzione restituisce None. Il parametro livello
# indica la profondita iniziale e vale 0 nella chiamata dalla radice.
def aggiungi_profondita(nodo: NaryTree, livello: int = 0) -> None:
    if nodo is None:
        return None
    nodo.value += livello
    for figlio in nodo.sons:
        aggiungi_profondita(figlio,livello+1)

# ESERCIZIO 12
# Restituire un dizionario che associa a ogni livello presente
# il numero di nodi a quel livello. La radice ha livello 0.
# Non modificare l'albero. Esempio: radice con due figli -> {0:1,1:2}.
def nodi_per_livello(nodo: NaryTree,livello: int = 0) -> dict[int, int]:
    if nodo is None:
        return {}
    diz = {}
    diz[livello] = 1
    for figlio in nodo.sons:
        sotto_diz = nodi_per_livello(figlio,livello + 1 )
        for k,v in sotto_diz.items():
            if k not in diz:
                diz[k] = v
            else:
                diz[k] += v
    return diz


# Funzione di supporto per verificare le modifiche, gia fornita.
def fotografia(nodo):
    return [nodo.value, [fotografia(figlio) for figlio in nodo.sons]]

def test_alberi():
    a = NaryTree(10, [NaryTree(5, [NaryTree(2), NaryTree(3)]), NaryTree(8, [NaryTree(7)])])
    b = NaryTree(4, [NaryTree(2, [NaryTree(2)]), NaryTree(2), NaryTree(9)])
    s = NaryTree('A', [NaryTree('B', [NaryTree('D')]), NaryTree('C')])
    ok = 0
    ok += check_test(conta_nodi, 6, a)
    ok += check_test(conta_nodi, 1, NaryTree(0))
    ok += check_test(conta_nodi, 5, b)
    ok += check_test(conta_foglie, 3, a)
    ok += check_test(conta_foglie, 1, NaryTree(0))
    ok += check_test(conta_foglie, 3, b)
    ok += check_test(concatena_valori, 'ABDC', s)
    ok += check_test(concatena_valori, '', NaryTree(''))
    ok += check_test(concatena_valori, 'xx', NaryTree('x', [NaryTree('x')]))
    ok += check_test(valori_al_livello, [10], a, 0)
    ok += check_test(valori_al_livello, [2,3,7], a, 2)
    ok += check_test(valori_al_livello, [], a, 5)
    ok += check_test(valori_al_livello, [2,2,9], b, 1)
    m = NaryTree(4, [NaryTree(2), NaryTree(3, [NaryTree(1)])])
    ok += check_test(aggiungi_profondita, None, m)
    ok += check_test(fotografia, [4, [[3, []], [4, [[3, []]]]]], m)
    m = NaryTree(-1)
    ok += check_test(aggiungi_profondita, None, m)
    ok += check_test(fotografia, [-1, []], m)
    ok += check_test(nodi_per_livello, {0:1,1:2,2:3}, a)
    ok += check_test(nodi_per_livello, {0:1}, NaryTree(0))
    ok += check_test(nodi_per_livello, {0:1,1:3,2:1}, b)
    print('Parte 2 - verifiche superate:', ok, '/ 20')


# PARTE 2B - ALBERI BINARI (dopo la relativa spiegazione)
# La classe è fornita. Un figlio assente è None.
from tree import BinaryTree

# ESERCIZIO 13
# Si definisca una funzione ricorsiva che riceve la radice di un albero
# binario di interi e restituisce il numero di nodi con esattamente un
# figlio. Un albero vuoto restituisce 0. Non modificare l'albero.
# Esempio: 10 ha figli 5 e 8; 8 ha solo il figlio destro 7. Risultato: 1.
def conta_un_figlio(nodo: BinaryTree | None) -> int:
    nodi = 0
    if nodo is None:
        return 0
    if nodo.left != None and nodo.right != None:
        return 0 + conta_un_figlio(nodo.left) + conta_un_figlio(nodo.right)
    if nodo.left != None and nodo.right is None:
        return 1 + conta_un_figlio(nodo.left)
    if nodo.right != None and nodo.left is None:
        return 1 + conta_un_figlio(nodo.right)

    return nodi

# ESERCIZIO 14
# Si definisca una funzione ricorsiva che restituisce la lista dei valori
# delle foglie di un albero binario, da sinistra a destra, con duplicati.
# Per un albero vuoto restituire []. Non modificare l'albero.
# Esempio: 10 ha figli 5 e 8; 8 ha solo il figlio destro 7. Risultato: [5,7].
def valori_foglie_binario(nodo: BinaryTree | None) -> list[int]:
    if nodo is None:
        return []
    lista = []
    if nodo.left is None and nodo.right is None:
        lista.append(nodo.value)
    else:
        lista.extend(valori_foglie_binario(nodo.left))
        lista.extend(valori_foglie_binario(nodo.right))
    return lista

def test_binari():
    a = BinaryTree(10, BinaryTree(5), BinaryTree(8, None, BinaryTree(7)))
    b = BinaryTree(1, BinaryTree(2, BinaryTree(3)))
    ok = 0
    ok += check_test(conta_un_figlio, 1, a)
    ok += check_test(conta_un_figlio, 2, b)
    ok += check_test(conta_un_figlio, 0, None)
    ok += check_test(conta_un_figlio, 0, BinaryTree(1))
    ok += check_test(valori_foglie_binario, [5,7], a)
    ok += check_test(valori_foglie_binario, [3], b)
    ok += check_test(valori_foglie_binario, [], None)
    ok += check_test(valori_foglie_binario, [2,2], BinaryTree(1,BinaryTree(2),BinaryTree(2)))
    print('Parte 2B: verifiche superate:', ok, '/ 8')



def test_ricorsione():
    superati = 0
    superati += check_test(somma_cifre_dispari, 16, 52731)
    superati += check_test(somma_cifre_dispari, 0, 246)
    superati += check_test(somma_cifre_dispari, 0, 0)
    superati += check_test(somma_cifre_dispari, 9, 9)
    superati += check_test(inverti, 'asac', 'casa')
    superati += check_test(inverti, '', '')
    superati += check_test(inverti, 'a', 'a')
    superati += check_test(inverti, 'abba', 'abba')
    superati += check_test(merge_sorted_lists, [1, 2, 3, 3, 4, 5, 6, 6, 7, 8], [2, 4, 6], [1, 3, 3, 5, 6, 7, 8])
    superati += check_test(merge_sorted_lists, [], [], [])
    superati += check_test(merge_sorted_lists, [1, 2], [], [1, 2])
    superati += check_test(merge_sorted_lists, [-2, -2, 0], [-2, 0], [-2])
    superati += check_test(estrai_positivi, [2, 4, 2], [2, [-3, 4], [0, [2]]])
    superati += check_test(estrai_positivi, [], [[], [-1, 0]])
    superati += check_test(estrai_positivi, [7], [[[7]]])
    superati += check_test(estrai_positivi, [], [])
    superati += check_test(genera_alternate, {'bab', 'aba'}, ['a', 'b'], 3)
    superati += check_test(genera_alternate, {''}, ['a'], 0)
    superati += check_test(genera_alternate, set(), ['a'], 2)
    superati += check_test(genera_alternate, {'ba', 'bc', 'ab', 'ac', 'cb', 'ca'}, ['a', 'b', 'c'], 2)
    superati += check_test(genera_alternate, set(), [], 1)
    superati += check_test(frequenze_annidate, {2: 2, 3: 2, -1: 1}, [2, [2, 3], [-1, [3]]])
    superati += check_test(frequenze_annidate, {}, [[], [[]]])
    superati += check_test(frequenze_annidate, {0: 3}, [0, [0, [0]]])
    superati += check_test(frequenze_annidate, {}, [])
    print("Test superati:", superati, "/ 25")

# PARTE 3: ESERCIZI AGGIUNTIVI DI DE SENSI
from typing import List, Tuple

# ESERCIZIO 15
# Implementare una funzione *ricorsiva* che data una lista contenente valori
# e sottoliste, ritorna una lista contenente tutti i valori. Ad esempio:
# [1, [2, 3]] => [1, 2, 3] e [1, [2, [3, 4]]] => [1, 2, 3, 4]
def flatten_list(elements: list) -> list:
    lista = []
    for elementi in elements:
        if type(elementi) == list:
            lista.extend(flatten_list(elementi))
        else:
            lista.append(elementi)
    return lista 
# ESERCIZIO 16
# I numeri di Tribonacci sono come i numeri di Fibonacci, ma ogni numero è funzione dei tre numeri
# di Tribonacci precedenti (anziché solo dei due precedenti come in Fibonacci).
# Ad esempio, tribonacci(n) = tribonacci(n-1) + tribonacci(n-2) + tribonacci(n-3).
# tribonacci(0) = tribonacci(1) = 0
# tribonacci(2) = 1
# Scrivere una funzione ricorsiva che dato n, restituisca l'n-esimo numero di Tribonacci
def tribonacci(n: int):
    if n <= 0:
        return 0
    if n == 2:
        return 1
    return tribonacci(n-1) + tribonacci(n-2) + tribonacci(n-3)

# ESERCIZIO 17
# Scrivere una funzione ricorsiva che data una lista di interi, restituisca il massimo
# La lista non è vuota. Non usare cicli for/while.
def max_recursive(l: List[int]) -> int:
    if len(l) == 1:
        return l[0]
    if l[0] > l[1]:
        l[1] = l[0]
    return max_recursive(l[1:])

# ESERCIZIO 18
# Scrivere una funzione ricorsive che calcola la somma dei numeri da 0 a n (incluso)
def sum_recursive(n: int) -> int:
    if n == 0:
        return 0
    return n + sum_recursive(n-1)
# ESERCIZIO 19
# Scrivere una funzione ricorsiva che calcoli la potenza di un numero,
# utilizzando la seguente formula: power_recursive(base, exp) = base * power_recursive(b, exp-1)
# exp è un intero non negativo. Non potete usare pow(...) o l'operatore **
def power_recursive(base: int, exp: int) -> int:
    if exp == 0:
        return 1
    return base * power_recursive(base,exp-1)

# ESERCIZIO 20
# Scrivere una funzione ricorsiva che controlla se un numero è un numero primo
# (controllando che non sia divisibile per tutti i numeri precedenti ad esso).
# La funzione prende in input il numero n da controllare, ed un divisore d (all'inizio d==2)
def is_prime_recursive(n: int, d=2) -> bool:
    if n <= 1:
        return False
    if d == n:
        return True
    if n % d == 0:
        return False
    return is_prime_recursive(n,d+1)

# PARTE 4: RIPASSO MATRICI (non richiede ricorsione)

# ESERCIZIO 21
# Scrivere una funzione che data una matrice di interi, restituisce la matrice trasposta
# Ad esempio:
# 5 2 9    ->  5 3 
# 3 1 0        2 1
#              9 0
def transpose(m : List[List[int]]) -> List[List[int]]:
    if not m or not m[0]:
        return []
    righe = len(m)
    colonne = len(m[0])
    return [[m[r][c] for r in range (righe)] for c in range(colonne)]

# ESERCIZIO 22
# Scrivere una funzione che date due matrici, restituisca una matrice
# equivalente alla somma fra le due matrici.
# Esempio:
#     1 0 1        1 2 1       2 2 2
#     2 1 1   +    2 3 1   =   4 4 2
#     0 1 1        4 2 2       4 3 3
#     1 1 2        1 2 3       2 3 5
# Restituire None se le due matrici non possono essere sommate.

def good(A,B): #funzione in piu per snellire, va bene anche dentro l'if.
    if A and B and len(A) == len(B) and all(
        len(A[i]) == len(B[i]) for i in range(len(A))
    ):
        return True
    else:
        return False



def matrix_matrix_sum(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    if good(A,B):
        H,W = len(A),len(A[0])
        for y in range(H):
            for x in range(W):
                A[y][x] += B[y][x]
        return A
    else:
        return None #non preoccuparti del rigo rosso! funziona!

# ESERCIZIO 23
# Scrivere una funzione che date due matrici, restituisca una matrice
# equivalente al prodotto fra le due matrici.
# Esempio:
#     1 0 1        1 2 1       5  4 3
#     2 1 1   x    2 3 1   =   8  9 5
#     0 1 1        4 2 2       6  5 3
#     1 1 2                    11 9 6
# Restituire None se le due matrici non possono essere moltiplicate.

'''
Funzione usata per snellire, le condizioni sono:
- A e B non vuote
- il numero di colonne di A deve essere uguale
al numero di colonne di B.
- tutte le righe di A o di B devono avere la stessa lunghezza
'''

def is_mul(A,B):
    return bool(
        A
        and B
        and len(A[0]) > 0
        and len(B[0]) > 0
        and all(len(riga) == len(A[0]) for riga in A)
        and all(len(riga) == len(B[0]) for riga in B)
        and len(A[0]) == len(B)
    )


def matrix_matrix_mul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    if is_mul(A,B):
        matrix_mult = [[0 for _ in range(len(B[0]))] for o in range(len(A))]
        B_T = transpose(B) # faccio la trasposta di B, cosi riutilizzo la funzione di prima ed evito 
        #passaggi
        #qui faccio il prodotto scalare, zip accoppia elemento di B ad elemento di B.
        return [[sum(a*b for a,b in zip(row_a,row_b)) for row_b in B_T] for row_a in A]

    else:
        return None

# PARTE 5: TORRE DI HANOI E PROBLEMA DELLO ZAINO

# ESERCIZIO 24
# La Torre di Hanoi (anche conosciuta come Torre di Lucas dal nome del suo inventore)
# è un rompicapo matematico composto da tre paletti e un certo numero di dischi di
# grandezza decrescente, che possono essere infilati in uno qualsiasi dei paletti.
# Il gioco inizia con tutti i dischi incolonnati su un paletto in ordine decrescente,
# in modo da formare un cono. Lo scopo del gioco è portare tutti i dischi su un paletto diverso,
# potendo spostare solo un disco alla volta e potendo mettere un disco solo su un altro disco più grande,
# mai su uno più piccolo.
# La soluzione base del gioco della torre di Hanoi si formula in modo ricorsivo.
#
# Siano i paletti etichettati con A, B e C, e i dischi numerati da 1 (il più piccolo) a n (il più grande).
# L’algoritmo si esprime come segue:
#
# Sposta i primi n-1 dischi da A a B. (Questo lascia il disco n da solo sul paletto A)
# Sposta il disco n da A a C
# Sposta n-1 dischi da B a C
#
# Scrivere una funziona che calcola il numero minimo di mosse necessarie per spostare
# gli n dischi da uno paletto all’altro.
def hanoi_moves(n: int) -> int:
    if n <= 0:
        return 0
    return 2 * hanoi_moves(n-1) + 1

# ESERCIZIO 25
# Scrivere una funzione che risolve il problema dello zaino.
# Dato una lista di tuple l=[(w0, v0), (w1, v1), ...], dove wi è
# il peso in kg dell'oggetto i-esimo, e vi è il suo valore in euro,
# scrivere una funzione che prenda in input la lista l, e un peso massimo W.
# La funzione deve restituire la somma dei valori degli oggetti in una lista
# r=[(wk, vk), (wj, vj), ...] contenente un sottoinsieme delle tuple di input,
# tale che la somma dei pesi sia minore o uguale a W e il valore totale (in euro)
# sia il massimo possibile
def knapsack(l: List[Tuple[int, int]], W: int) -> int:

    def fgh(i,cap):
        if i == len(l) or cap <= 0:
            return 0
        w,v = l[i]
        senza_oggetto = fgh(i+1,cap)
        if w <= cap:
            con_oggetto = v + fgh(i+1,cap-w)
            return max(senza_oggetto,con_oggetto)
        return senza_oggetto
    return fgh(0,W)




def test_aggiuntivi():
    check_test(flatten_list, [1, 2, 3], [1, [2, 3]])
    check_test(flatten_list, [1, 2, 3, 4], [1, [2, [3, 4]]])
    check_test(flatten_list, [1, 2, 3, 4, 5, 6, 7, 8],
               [1, [2, [3, 4], 5, [6, [7, 8]]]])
    check_test(tribonacci, 0, 0)
    check_test(tribonacci, 0, 1)
    check_test(tribonacci, 1, 2)
    check_test(tribonacci, 66012, 21)
    check_test(max_recursive, 100, [0, 1, 2, 100, 3, 4, 7])
    check_test(max_recursive, 200, [200, 1, 2, 100, 3, 4, 7])
    check_test(max_recursive, 337, [0, 1, 2, 100, 3, 4, 337])
    for t in range(10):
        check_test(sum_recursive, sum(range(t+1)), t)
    for base in range(3):
        for exp in range(3):
            check_test(power_recursive, base**exp, base, exp)
    check_test(is_prime_recursive, False, 1)
    check_test(is_prime_recursive, True, 2)
    check_test(is_prime_recursive, True, 3)
    check_test(is_prime_recursive, False, 4)
    check_test(is_prime_recursive, True, 5)
    check_test(is_prime_recursive, False, 6)
    check_test(is_prime_recursive, False, 35)
    check_test(is_prime_recursive, True, 89)


def test_matrici():
    check_test(transpose, [[5, 3], [2, 1]], [[5, 2], [3, 1]])
    check_test(transpose, [[5, 3], [2, 1], [9, 0]], [[5, 2, 9], [3, 1, 0]])
    check_test(transpose, [[5, 3]], [[5], [3]])
    check_test(transpose, [[5], [3]], [[5, 3]])
    check_test(matrix_matrix_sum, [[2, 2, 2], [4, 4, 2], [4, 3, 3], [2, 3, 5]], [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1, 2, 1], [2, 3, 1], [4, 2, 2], [1, 2, 3]])
    check_test(matrix_matrix_sum, None, [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1, 2], [2, 3], [4, 2], [1, 2]])
    check_test(matrix_matrix_sum, None, [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1, 2, 1], [2, 3, 1], [4, 2, 2]])
    check_test(matrix_matrix_mul, [[5, 4, 3], [8, 9, 5], [6, 5, 3], [11, 9, 6]], [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1, 2, 1], [2, 3, 1], [4, 2, 2]])
    check_test(matrix_matrix_mul, [[5], [8], [6], [11]], [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1], [2], [4]])
    check_test(matrix_matrix_mul, None, [[1, 0, 1], [2, 1, 1], [0, 1, 1], [1, 1, 2]], [[1, 2, 1], [2, 3, 1]])


def test_hanoi_zaino():
    for n in range(1, 20):
        check_test(hanoi_moves, 2**n - 1, n)
    check_test(knapsack, 220, [(10, 60), (20, 100), (30, 120)], 50)
    check_test(knapsack, 90, [(5, 10), (4, 40), (6, 30), (3, 50)], 10)


if __name__ == "__main__":
    # Commentare le sezioni che non si desidera verificare.
    #test_ricorsione()
    test_alberi()
    test_binari()
    test_aggiuntivi()
    test_matrici()
    test_hanoi_zaino()
