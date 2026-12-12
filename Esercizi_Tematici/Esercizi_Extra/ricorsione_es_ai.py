"""
Raccolta di 20 esercizi sulla ricorsione in Python.
Regole generali:
- Usare la ricorsione (evitare cicli for/while dove non strettamente previsto).
- Non modificare le firme delle funzioni.
- Eseguire il file per verificare gli assert di test in fondo.
"""

from typing import Any, List, Tuple


# ==============================================================================
# LIVELLO 1: NUMERI E OPERAZIONI ARITMETICHE
# ==============================================================================

# ESERCIZIO 1
# Si definisca una funzione ricorsiva che riceve un intero non negativo n e
# restituisce la somma delle sue cifre dispari. Se non ci sono cifre dispari
# restituisce 0. Non usare cicli né convertire n in stringa.
# Esempio: 52731 -> 16 (5 + 7 + 3 + 1).
def somma_cifre_dispari(n: int) -> int:
    pass


# ESERCIZIO 2
# Si definisca una funzione ricorsiva che riceve un intero non negativo n e
# restituisce quante volte compare la cifra 0 nella sua rappresentazione
# decimale. Attenzione: per n == 0 deve restituire 1. Non convertire in stringa.
# Esempio: 102050 -> 3.
def conta_zeri(n: int) -> int:
    pass


# ESERCIZIO 3
# Si definisca una funzione ricorsiva che calcola a elevato alla b (a ** b)
# per a intero e b intero non negativo, senza usare l'operatore ** né pow().
# Sfruttare l'idea di elevamento a potenza veloce: se b è pari, a^b = (a^(b//2))^2.
# Esempio: potenza_veloce(2, 10) -> 1024.
def potenza_veloce(a: int, b: int) -> int:
    pass


# ESERCIZIO 4
# Si definisca una funzione ricorsiva che calcola il Massimo Comun Divisore
# (MCD) tra due interi non negativi a e b (non entrambi zero) usando
# l'algoritmo di Euclide: MCD(a, 0) = a, MCD(a, b) = MCD(b, a % b).
# Esempio: mcd(48, 18) -> 6.
def mcd(a: int, b: int) -> int:
    pass


# ESERCIZIO 5
# Si definisca una funzione ricorsiva che dato un intero positivo n calcola
# la radice digitale: somma ripetutamente le cifre di n finché non rimane
# un numero di una sola cifra (< 10). Non convertire n in stringa.
# Esempio: 9875 -> 9+8+7+5=29 -> 2+9=11 -> 1+1=2.
def radice_digitale(n: int) -> int:
    pass


# ==============================================================================
# LIVELLO 2: STRINGHE
# ==============================================================================

# ESERCIZIO 6
# Si definisca una funzione ricorsiva che riceve una stringa s e restituisce
# True se s è palindroma (si legge uguale da sinistra a destra e viceversa),
# False altrimenti. Non usare slicing inverso s[::-1] né reversed().
# Esempio: "radar" -> True, "python" -> False.
def is_palindroma(s: str) -> bool:
    pass


# ESERCIZIO 7
# Si definisca una funzione ricorsiva che riceve una stringa s e restituisce
# una nuova stringa in cui tutte le vocali ('a', 'e', 'i', 'o', 'u', sia
# minuscole che maiuscole) sono state rimosse.
# Esempio: "Ricorsione" -> "Rcrsn".
def rimuovi_vocali(s: str) -> str:
    pass


# ESERCIZIO 8
# Si definisca una funzione ricorsiva che riceve una stringa s e comprime
# eventuali caratteri adiacenti duplicati lasciandone una sola occorrenza.
# Esempio: "aaabbcdddda" -> "abcda".
def comprimi_adiacenti(s: str) -> str:
    pass


# ESERCIZIO 9
# Si definisca una funzione ricorsiva che riceve una stringa s contenente
# parentesi tonde '(' e ')' (ed eventualmente altri caratteri) e restituisce
# True se le parentesi sono correttamente bilanciate, False altrimenti.
# Suggerimento: usa una funzione interna con indice e contatore di parentesi aperte.
# Esempio: "(a + (b * c))" -> True, "(()" -> False, ")(" -> False.
def parentesi_bilanciate(s: str) -> bool:
    pass


# ESERCIZIO 10
# Si definisca una funzione ricorsiva che riceve una stringa s e restituisce
# il numero di sottostringhe non sovrapposte uguali a "ab" presenti in s.
# Esempio: "ababbaab" -> 3.
def conta_ab(s: str) -> int:
    pass


# ==============================================================================
# LIVELLO 3: LISTE E STRUTTURE ANNIDATE
# ==============================================================================

# ESERCIZIO 11
# Si definisca una funzione ricorsiva che riceve una lista non vuota di interi
# l e restituisce il valore massimo presente nella lista senza usare max()
# sull'intera lista (puoi usare max tra due singoli valori).
# Esempio: [3, 17, 4, 29, 8] -> 29.
def massimo_lista(l: List[int]) -> int:
    pass


# ESERCIZIO 12
# Si definisca una funzione ricorsiva che riceve una lista di interi l e
# restituisce True se gli elementi sono ordinati in senso strettamente
# crescente (l[0] < l[1] < ...), False altrimenti. Liste vuote o di 1
# elemento restituiscono True.
# Esempio: [1, 4, 7, 12] -> True, [1, 4, 4, 9] -> False.
def strettamente_crescente(l: List[int]) -> bool:
    pass


# ESERCIZIO 13
# Si definisca una funzione ricorsiva che implementa la ricerca binaria su una
# lista ordinata l di interi. Restituisce l'indice di target se presente,
# oppure -1 se non è presente.
# Esempio: ricerca_binaria([2, 5, 8, 12, 16, 23], 16) -> 4.
def ricerca_binaria(l: List[int], target: int) -> int:
    pass


# ESERCIZIO 14
# Si definisca una funzione ricorsiva che riceve una lista che può contenere
# interi oppure altre liste annidate a profondità arbitraria, e restituisce
# una lista piatta (1D) con tutti gli interi nello stesso ordine.
# Esempio: [1, [2, [3, 4], 5], [], 6] -> [1, 2, 3, 4, 5, 6].
def appiattisci(l: List[Any]) -> List[int]:
    pass


# ESERCIZIO 15
# Si definisca una funzione ricorsiva che riceve una lista annidata di interi
# (come nell'esercizio precedente) e restituisce la somma di tutti gli interi
# moltiplicati per la loro profondità di annidamento (la lista esterna ha
# profondità 1).
# Esempio: [1, [2, [3]]] -> 1*1 + 2*2 + 3*3 = 14.
def somma_pesata_profondita(l: List[Any]) -> int:
    pass


# ==============================================================================
# LIVELLO 4: SCELTE MULTIPLE, COMBINAZIONI E BACKTRACKING
# ==============================================================================

# ESERCIZIO 16
# Un bambino sale una scala di n gradini potendo fare 1, 2 oppure 3 gradini
# alla volta. Scrivere una funzione ricorsiva che restituisce il numero di
# modi distinti in cui può arrivare esattamente in cima (gradino n).
# Per n == 0 restituire 1; per n < 0 restituire 0.
# Esempio: n = 4 -> 7 modi.
def conta_modi_scala(n: int) -> int:
    pass


# ESERCIZIO 17
# Si definisca una funzione ricorsiva che riceve una lista di interi positivi l
# e un intero target, e restituisce True se esiste almeno un sottoinsieme di
# elementi di l la cui somma è esattamente uguale a target, False altrimenti.
# (Simile allo zaino: per ogni elemento scegli se prenderlo o non prenderlo).
# Esempio: esiste_somma_sottoinsieme([3, 34, 4, 12, 5, 2], 9) -> True (4 + 5).
def esiste_somma_sottoinsieme(l: List[int], target: int) -> bool:
    pass


# ESERCIZIO 18
# Si definisca una funzione ricorsiva che riceve una stringa s di caratteri
# distinti e restituisce la lista di tutti i suoi possibili sottoinsiemi
# (power set), in qualsiasi ordine.
# Esempio: "ab" -> ["", "b", "a", "ab"].
def tutti_sottoinsiemi(s: str) -> List[str]:
    pass


# ESERCIZIO 19
# Si definisca una funzione ricorsiva che riceve una lista di tagli di monete
# (interi positivi) e un importo target, e restituisce il numero MINIMO di
# monete necessarie per formare esattamente target. Se non è possibile
# formare target, restituisce -1. Ogni taglio può essere usato infinite volte.
# Esempio: minimo_monete([1, 3, 4], 6) -> 2 (3 + 3).
def minimo_monete(monete: List[int], target: int) -> int:
    pass


# ESERCIZIO 20
# Data una griglia 2D di dimensioni r x c (matrice di 0 e 1, dove 0 indica una
# cella libera e 1 un ostacolo), un robot parte da (0, 0) e vuole raggiungere
# (r - 1, c - 1) muovendosi SOLO verso destra (i, j + 1) o verso il basso
# (i + 1, j). Scrivere una funzione ricorsiva che conta quanti percorsi
# validi esistono. Se partenza o arrivo sono bloccati (1), restituisce 0.
# Esempio: [[0, 0, 0], [0, 1, 0], [0, 0, 0]] -> 2.
def conta_percorsi_griglia(griglia: List[List[int]]) -> int:
    pass


# ==============================================================================
# TEST DI VERIFICA
# ==============================================================================
if __name__ == "__main__":
    # Test Esercizio 1
    assert somma_cifre_dispari(52731) == 16
    assert somma_cifre_dispari(2468) == 0
    assert somma_cifre_dispari(0) == 0

    # Test Esercizio 2
    assert conta_zeri(102050) == 3
    assert conta_zeri(0) == 1
    assert conta_zeri(12345) == 0

    # Test Esercizio 3
    assert potenza_veloce(2, 10) == 1024
    assert potenza_veloce(5, 0) == 1
    assert potenza_veloce(3, 5) == 243

    # Test Esercizio 4
    assert mcd(48, 18) == 6
    assert mcd(17, 5) == 1
    assert mcd(20, 0) == 20

    # Test Esercizio 5
    assert radice_digitale(9875) == 2
    assert radice_digitale(7) == 7
    assert radice_digitale(999) == 9

    # Test Esercizio 6
    assert is_palindroma("radar") is True
    assert is_palindroma("python") is False
    assert is_palindroma("") is True
    assert is_palindroma("a") is True

    # Test Esercizio 7
    assert rimuovi_vocali("Ricorsione") == "Rcrsn"
    assert rimuovi_vocali("AEIOUaeiou") == ""
    assert rimuovi_vocali("xyz") == "xyz"

    # Test Esercizio 8
    assert comprimi_adiacenti("aaabbcdddda") == "abcda"
    assert comprimi_adiacenti("") == ""
    assert comprimi_adiacenti("aaaa") == "a"

    # Test Esercizio 9
    assert parentesi_bilanciate("(a + (b * c))") is True
    assert parentesi_bilanciate("(()") is False
    assert parentesi_bilanciate(")(") is False
    assert parentesi_bilanciate("") is True

    # Test Esercizio 10
    assert conta_ab("ababbaab") == 3
    assert conta_ab("aaa") == 0
    assert conta_ab("ab") == 1

    # Test Esercizio 11
    assert massimo_lista([3, 17, 4, 29, 8]) == 29
    assert massimo_lista([-10, -3, -25]) == -3
    assert massimo_lista([42]) == 42

    # Test Esercizio 12
    assert strettamente_crescente([1, 4, 7, 12]) is True
    assert strettamente_crescente([1, 4, 4, 9]) is False
    assert strettamente_crescente([]) is True
    assert strettamente_crescente([5]) is True

    # Test Esercizio 13
    assert ricerca_binaria([2, 5, 8, 12, 16, 23], 16) == 4
    assert ricerca_binaria([2, 5, 8, 12, 16, 23], 2) == 0
    assert ricerca_binaria([2, 5, 8, 12, 16, 23], 99) == -1
    assert ricerca_binaria([], 5) == -1

    # Test Esercizio 14
    assert appiattisci([1, [2, [3, 4], 5], [], 6]) == [1, 2, 3, 4, 5, 6]
    assert appiattisci([]) == []
    assert appiattisci([[[1]]]) == [1]

    # Test Esercizio 15
    assert somma_pesata_profondita([1, [2, [3]]]) == 14
    assert somma_pesata_profondita([1, 2, 3]) == 6
    assert somma_pesata_profondita([]) == 0

    # Test Esercizio 16
    assert conta_modi_scala(4) == 7
    assert conta_modi_scala(3) == 4
    assert conta_modi_scala(0) == 1

    # Test Esercizio 17
    assert esiste_somma_sottoinsieme([3, 34, 4, 12, 5, 2], 9) is True
    assert esiste_somma_sottoinsieme([3, 34, 4, 12, 5, 2], 30) is False
    assert esiste_somma_sottoinsieme([], 0) is True

    # Test Esercizio 18
    assert sorted(tutti_sottoinsiemi("ab")) == sorted(["", "b", "a", "ab"])
    assert sorted(tutti_sottoinsiemi("")) == [""]
    assert len(tutti_sottoinsiemi("abc")) == 8

    # Test Esercizio 19
    assert minimo_monete([1, 3, 4], 6) == 2
    assert minimo_monete([2], 3) == -1
    assert minimo_monete([1, 2, 5], 0) == 0

    # Test Esercizio 20
    assert conta_percorsi_griglia([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert conta_percorsi_griglia([[0, 1], [0, 0]]) == 1
    assert conta_percorsi_griglia([[1, 0], [0, 0]]) == 0

    print("Tutti i test sono passati con successo!")

