# Tenere tree.py e nary_tree.py nella stessa cartella.
# Laboratorio di ricorsione - 2 dicembre 2026 - Canale MZ
# Completare le funzioni senza modificarne la firma.
# Ogni esercizio richiede una soluzione ricorsiva (anche ausiliaria).
# I cicli sono ammessi salvo dove esplicitamente vietati.
# Eseguire questo file per confrontare risultati e valori attesi.

# PARTE 1 - RICORSIONE (LEZIONI 16 E 17)

# ESERCIZIO 1
# Si definisca una funzione ricorsiva che riceve un intero non negativo n e
# restituisce la somma delle sue cifre dispari. Se non ci sono cifre dispari
# restituisce 0. Non usare cicli né convertire n in stringa. Esempio: 52731
# -> 16.
def somma_cifre_dispari(n: int) -> int:
    if n == 0:
        return 0
    cifra = n % 10
    if cifra % 2 != 0:
        return cifra + somma_cifre_dispari(n//10)
    else:
        return somma_cifre_dispari(n//10)
print(somma_cifre_dispari(52731))
# ESERCIZIO 2
# Si definisca una funzione ricorsiva che restituisce una nuova stringa
# contenente i caratteri di s in ordine inverso. Non usare cicli, reversed()
# o slicing con passo negativo. Esempio: 'casa' -> 'asac'.
def inverti(s: str) -> str:
    if s == "":
        return ""
    return inverti(s[1:]) + s[0]

# ESERCIZIO 3
# Date due liste di interi ordinate in ordine crescente, restituire una
# nuova lista ordinata contenente tutti gli elementi di entrambe,
# conservando i duplicati. Non modificare gli input. Non usare sort/sorted
# né cicli. Adattamento ricorsivo di esercizi13.py: non è richiesto un costo
# lineare delle copie delle liste. Esempio: [2,4,6], [1,3,3,5,6,7,8] ->
# [1,2,3,3,4,5,6,6,7,8].
def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
  if not list1:
    return list(list2)
  if not list2:
    return list(list1)
  if list2[0] >= list1[0]:
    return [list1[0]] + merge_sorted_lists(list1[1:], list2)
  return [list2[0]] + merge_sorted_lists(list1, list2[1:])


# ESERCIZIO 4
# Data una lista contenente interi e sottoliste annidate a profondità
# arbitraria, restituire una lista semplice con tutti gli interi
# strettamente positivi, nell'ordine in cui si incontrano da sinistra a
# destra. Conservare i duplicati. Non modificare L. Esempio:
# [2,[-3,4],[0,[2]]] -> [2,4,2].
def estrai_positivi(L: list) -> list[int]:
    lista = []
    for elemento in L:
        if type(elemento) == list:
            lista.extend(estrai_positivi(elemento))
        elif elemento > 0:
            lista.append(elemento)
    return lista

# ESERCIZIO 5
# Dato un alfabeto di caratteri distinti e un intero non negativo k,
# restituire l'insieme delle stringhe di lunghezza esattamente k in cui due
# caratteri adiacenti non sono mai uguali. Sono ammesse ripetizioni non
# consecutive. Per k=0 restituire {""}. Non usare itertools. Esempio:
# ['a','b'], 3 -> {'aba','bab'}.
def genera_alternate(alfabeto: list[str], k: int) -> set[str]:
    if k < 0:
        raise ValueError("k deve essere un intero non negativo")
    if k == 0:
        return {""}
    if not alfabeto:
        return set()
    if k == 1:
        return set(alfabeto)

    precedenti = genera_alternate(alfabeto, k - 1)
    return {
        s + ch
        for s in precedenti
        for ch in alfabeto
        if ch != s[-1]
    }


# ESERCIZIO 6 - approfondimento facoltativo
# Data una lista di interi e sottoliste annidate, restituire un dizionario
# che associa a ogni intero il numero delle sue occorrenze a qualsiasi
# profondità. Non modificare L. Esempio: [2,[2,3],[-1,[3]]] ->
# {2:2,3:2,-1:1}.
def frequenze_annidate(L: list) -> dict[int, int]:
    diz = {}
    for elemento in L:
        if type(elemento) == list:
            sotto_diz = frequenze_annidate(elemento)
            for k,v in sotto_diz.items():
                if k not in diz:
                    diz[k] = v
                else:
                    diz[k] += v
        elif elemento not in diz:
            diz[elemento] = 1
        else:
            diz[elemento] += 1
            
    return diz

def check_test(funzione, atteso, *argomenti):
    try:
        risultato = funzione(*argomenti)
        print(funzione.__name__, repr(argomenti), 'OK' if risultato == atteso else 'NON OK', 'ottenuto:', repr(risultato), 'atteso:', repr(atteso))
        return risultato == atteso
    except Exception as errore:
        print(funzione.__name__, 'ERRORE:', errore)
        return False

if __name__ == '__main__':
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


# ================================================================
# PARTE 2 - ALBERI N-ARI (dopo la spiegazione degli alberi)
# Esercizi 7-9 adattati da De Sensi, esercizi12.py.
# Esercizi 10-12 di consolidamento. Il 12 e facoltativo.
# La classe NaryTree e fornita: non modificarla.
# Tutti gli alberi sono finiti, non vuoti e senza nodi condivisi.
# Ogni esercizio richiede una soluzione ricorsiva.
# ================================================================
from nary_tree import NaryTree

# ESERCIZIO 7
# Si definisca una funzione ricorsiva che restituisce il numero di nodi
# dell'albero, inclusa la radice. Non modificare l'albero.
def conta_nodi(nodo: NaryTree) -> int:
    pass

# ESERCIZIO 8
# Restituire il numero di nodi privi di figli. Un albero con un solo
# nodo ha una foglia. Non modificare l'albero.
def conta_foglie(nodo: NaryTree) -> int:
    pass

# ESERCIZIO 9
# Dato un albero con valori stringa, restituire la concatenazione dei
# valori visitando prima la radice e poi i sottoalberi da sinistra a
# destra. Non aggiungere separatori e non modificare l'albero.
# Esempio: A con figli B (figlio D) e C -> "ABDC".
def concatena_valori(nodo: NaryTree) -> str:
    pass

# ESERCIZIO 10
# Dato un albero di interi e un livello k >= 0, restituire la lista
# dei valori dei nodi esattamente a quel livello, da sinistra a destra.
# La radice ha livello 0. Conservare i duplicati. Se il livello non
# esiste, restituire []. Non modificare l'albero.
def valori_al_livello(nodo: NaryTree, k: int) -> list[int]:
    pass

# ESERCIZIO 11
# Modificare direttamente un albero di interi aggiungendo a ciascun
# valore la profondita del nodo (radice a livello 0). Non modificare
# la struttura. La funzione restituisce None. Il parametro livello
# indica la profondita iniziale e vale 0 nella chiamata dalla radice.
def aggiungi_profondita(nodo: NaryTree, livello: int = 0) -> None:
    pass

# ESERCIZIO 12
# Restituire un dizionario che associa a ogni livello presente
# il numero di nodi a quel livello. La radice ha livello 0.
# Non modificare l'albero. Esempio: radice con due figli -> {0:1,1:2}.
def nodi_per_livello(nodo: NaryTree) -> dict[int, int]:
    pass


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

if __name__ == '__main__':
    # Test sugli alberi N-ari.
    # test_alberi()  # Attivare dopo la spiegazione degli alberi N-ari.
    pass

# PARTE 2B - ALBERI BINARI (dopo la relativa spiegazione)
# La classe è fornita. Un figlio assente è None.
from tree import BinaryTree

# ESERCIZIO 13
# Si definisca una funzione ricorsiva che riceve la radice di un albero
# binario di interi e restituisce il numero di nodi con esattamente un
# figlio. Un albero vuoto restituisce 0. Non modificare l'albero.
# Esempio: 10 ha figli 5 e 8; 8 ha solo il figlio destro 7. Risultato: 1.
def conta_un_figlio(nodo: BinaryTree | None) -> int:
    pass

# ESERCIZIO 14
# Si definisca una funzione ricorsiva che restituisce la lista dei valori
# delle foglie di un albero binario, da sinistra a destra, con duplicati.
# Per un albero vuoto restituire []. Non modificare l'albero.
# Esempio: 10 ha figli 5 e 8; 8 ha solo il figlio destro 7. Risultato: [5,7].
def valori_foglie_binario(nodo: BinaryTree | None) -> list[int]:
    pass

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

if __name__ == '__main__':
    # test_binari()  # Attivare dopo la spiegazione degli alberi binari.
    pass
