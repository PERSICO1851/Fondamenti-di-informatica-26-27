#!/usr/bin/env python3
# -*- coding: utf-8 -*-

################################################################################
################################################################################
################################################################################

""" Operazioni da fare PRIMA DI TUTTO:
 1) Salvare il file come program.py
 2) Assegnare le variabili sottostanti con il tuo
    NOME, COGNOME, NUMERO DI MATRICOLA
"""
nome       = "ciao"
cognome    = "fefr"
matricola  = "242343"

################################################################################
"""
Per superare la prova è necessario:
    - ottenere un punteggio maggiore o uguale a 18 (15 se con DSA)

Il voto finale è la somma dei punteggi dei problemi risolti.

IMPORTANTE: è proibito importare altre librerie

IMPORTANTE: impostare DEBUG = True in `grade.py` per aumentare il livello
di debug e conoscere dove un esercizio genera errore.
Ricordare che per testare e valutare la ricorsione è necessario
impostare DEBUG = False
"""
################################################################################

# %% ----------------------------------- FUNC1 ------------------------- #
''' func1: 3 punti
Si definisca la funzione 
	func1(D1 : dict[str,int], D2 : dict[int,int], D3 : dict[int,str] ) -> list[str]
che riceve come argomenti:
- D1: un dizionario con chiavi stringa e valori interi
- D2: un dizionario con chiavi interi  e valori interi
- D3: un dizionario con chiavi interi  e valori stringa
e che ritorna la lista di stringhe ottenuta concatenando le chiavi di D1 con i valori di D3
indicati dall'associazione D2 tra valori di D1 e chiavi di D3 se presenti)

La lista deve essere ordinata in ordine crescente di lunghezza e, a parimerito, in ordine decrescente alfabetico.

Esempio:
D1 = { 'uno' : 1 , 'due' : 2, 'tre' : 3 }
D2 = { 1 : 5     , 3 : 12   , 5 : 9 }
D3 = { 12 : 'papere', 90 : 'cavalli', 5 : 'sogliole' }

expected: ['trepapere', 'unosogliole']
'''

def func1(D1 : dict[str,int], D2 : dict[int,int], D3 : dict[int,str] ) -> list[str]:
    out = []
    for key,value in D2.items():
        a = ""
        for kei,values in D1.items():
            if values == key:
                a = kei
        b = D3.get(value)
        if a == "" or b == None:
            continue
        out.append(str(a)+str(b))
    return sorted(out,key = lambda x:(len(x),[-ord(c) for c in x]))
    ## Scrivi qui il tuo codice


# esempio
D1 = { 'uno' : 1 , 'due' : 2, 'tre' : 3 }
D2 = { 1 : 5     , 3 : 12   , 5 : 9 }
D3 = { 12 : 'papere', 90 : 'cavalli', 5 : 'sogliole' }

print(func1(D1,D2,D3))

# %% ----------------------------------- FUNC2 ------------------------- #
''' func2: 3 punti
Si definisca la funzione 
	func2(L1 : list[int], L2 : list[int], L3 : list[int] ) -> tuple[set[int],set[int]]
che riceve come argomenti 3 liste di interi L1, L2 ed L3, e che torna i due insiemi:
- S1 : l'insieme degli elementi che appaiono in una sola lista
- S2 : l'insieme degli elementi che appaiono in tutte le liste

Esempio:
L1 = [ 1, 2, 6, 2, 8, 4, 9, 1, 7 ]
L2 = [ 5, 6, 1, 8, 3, 2 ]
L3 = [ 10, 8, 9, 1, 2, 8, 9, 6, 10 ]

expected: ({3, 4, 5, 7, 10}, {8, 1, 2, 6})
'''
def func2(L1 : list[int], L2 : list[int], L3 : list[int] ) -> tuple[set[int],set[int]]:
    L1,L2,L3 = list(set(L1)),list(set(L2)),list(set(L3))
    L_completa = L1 + L2 + L3
    l1,l2 = set(),set()
    for elem in L_completa:
        if L_completa.count(elem) == 1:
            l1.add(elem)
        if L_completa.count(elem) == 3:
            l2.add(elem)
    ## Scrivi qui il tuo codice
    return (l1,l2)


# esempio
L1 = [ 1, 2, 6, 2, 8, 4, 9, 1, 7 ]
L2 = [ 5, 6, 1, 8, 3, 2 ]
L3 = [ 10, 8, 9, 1, 2, 8, 9, 6, 10 ]
print(func2(L1,L2,L3))

# %% ----------------------------------- FUNC3 ------------------------- #
""" func3: 6 punti

Si definisca la funzione 
    func3(input_filename:str, output_filename:str) -> int
che riceve come argomenti:
- input_filename: il percorso di un file di testo che contiene una matrice 
    rettangolare di interi di dimensioni N righe per 2N colonne
- output_filename: il percorso di un file in cui dovete scrivere una matrice
    triangolare NxN 
La funzione deve leggere la matrice di interi n x 2N e trasformarla 
in una matrice triangolare in cui alla riga i-esima sono presenti i+1 valori
- i primi i sono gli stessi della riga corrispondente
- l'ultimo è la somma dei rimanenti
La funzione deve inoltre tornare la somma di tutti gli ultimi elementi della 
matrice triangolare.

Esempio: il file func3/in_5.txt contiene la matrice
    -56 29 -34 -27 9 63 43 -30 -84 -9 
    37 7 17 40 -76 75 -11 -8 -17 66 
    -1 -13 77 -19 -92 53 59 -98 -50 60 
    -83 4 -54 23 -66 15 48 27 49 -1 
    43 79 57 -77 -1 29 34 31 13 99 
che deve essere trasformata nella matrice
    -96
    37 93
    -1 -13 -10
    -83 4 -54 95
    43 79 57 -77 205

risultato: 287
"""

def func3(input_filename, output_filename):
    matrix = []
    somma = 0
    with open(input_filename) as f:
        f_lette = f.read().splitlines()
        for riga in f_lette:
            matrix.append(riga.split())
    H,W = len(matrix),len(matrix[0])
    with open(output_filename,'w') as f:
        cont = 0
        for riga in matrix:
            somm_loc = 0
            for i in range(cont,W):
                somm_loc += int(riga[i])
            somma += somm_loc
            for i in range(cont):
                f.write(riga[i] + " ")
            f.write(str(somm_loc) + "\n")
            cont += 1

    return somma
    ## Scrivi qui il tuo codice

# %% ----------------------------------- FUNC4 ------------------------- #
""" func4: 8 punti
Si definisca la funzione 
    func4(file_png_in : str) -> tuple[int, int]
che riceve come argomenti il nome di un file PNG che contiene, su sfondo
nero, fiocchi di neve e alberi di natale.

Il fiocco di neve è formato da 5 pixel uguali a forma di croce (C=colore, .=nero)
C.C
.C.
C.C
mentre gli alberi di natale sono formati da 10 pixel uguali come segue
..C..
.CCC.
CCCCC
..C..

La funzione conta quanti fiocchi di neve e quanti alberi di natale ci sono e ritorna
la coppia
    FIOCCHI,ALBERI

"""
import images

NERO = (0, 0, 0)
DIAGS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
ALBERO = [
    (-1, 1), (0, 1), (1, 1),
    (-2, 2), (-1, 2), (0, 2), (1, 2), (2, 2),
    (0, 3),
]

def isbounded(x, y, H, W):
    return 0 <= x < W and 0 <= y < H

def match_forma(x, y, offsets, H, W, img, img_bool):
    colore = img[y][x]
    if colore == NERO:
        return False
    coords = [(x + dx, y + dy) for dx, dy in offsets]
    if all(isbounded(px, py, H, W) and img[py][px] == colore for px, py in coords):
        for px, py in coords:
            img_bool[py][px] = True
        return True
    return False

def func4(file_png_in: str) -> tuple[int, int]:
    img = images.load(file_png_in)
    H, W = len(img), len(img[0])
    img_bool = [[False] * W for _ in range(H)]
    fiocci = alberi = 0
    for y in range(H):
        for x in range(W):
            if not img_bool[y][x]:
                img_bool[y][x] = True
                if match_forma(x, y, DIAGS, H, W, img, img_bool):
                    fiocci += 1
                elif match_forma(x, y, ALBERO, H, W, img, img_bool):
                    alberi += 1
    return fiocci, alberi


    ## Scrivi qui il tuo codice




# %% ----------------------------------- EX.1 ------------------------- #
"""
Ex1: 6 punti

Si definisca la funzione ex1(dirin:str, parole:list[str]) -> dict[str,int]
ricorsiva o che utilizza funzioni o metodi ricorsivi, che riceve come argomenti
- dirin: il percorso di una directory
- parole: una lista di parole

La funzione torna un dizionario che ha come chiavi le parole 
e come valori il numero di file '.txt' che contengono quella parola. 

AVVISO 0: Definite la funzione ricorsiva a livello più esterno altrimenti
non supera il test di ricorsione.

AVVISO 1: Si consiglia di utilizzare le funzioni os.listdir,
os.path.isfile e os.path.isdir e NON la funzione os.join in
Windows. Utilizzare la concatenazione tra stringhe con il carattere '/'.

AVVISO 2: è vietato utilizzare la funzione os.walk o importare altre librerie

"""
import os

def merge(dic1, dic2):
    for key, value in dic2.items():
        dic1[key] = dic1.get(key, 0) + value
    return dic1

def ex1(dirin:str, parole:list[str]) -> dict[str,int]:
    percorso = dirin + "/"
    diz = {parola:0 for parola in parole}
    print(parole)
    for elem in os.listdir(dirin):
        if os.path.isfile(percorso+elem) and elem.endswith(".txt"):
            parola = elem.split(".")[0]
            file = percorso + elem
            with open(file) as f:
                words = list(set(f.read().split()))
                for p in parole:
                    diz[p] += words.count(p)
        if os.path.isdir(percorso+elem):
            diz = merge(diz,ex1(percorso+elem,parole))


    return diz
    ## Scrivi qui il tuo codice


# %% ----------------------------------- EX.1 ------------------------- #
"""
Ex2: 6 punti

Si definisca la funzione ex2(root:BinaryTree), 
ricorsiva o che utilizza funzioni o metodi ricorsivi,
che per ogno nodo dell'albero binario root scambia il sottoalbero
sinistro con quello destro solo sui livelli dispari (root=0)
La funzione ritorna il numero di scambi fatti.

AVVISO: Definite la funzione ricorsiva a livello più esterno altrimenti
non supera il test di ricorsione.

"""
def ex2(root: BinaryTree, livello: int = 0) -> int:
    scambi = 0
    if root is None:
        return scambi

    if livello % 2 == 1  and (root.left or root.right):
        root.right, root.left = root.left, root.right
        scambi += 1

    scambi += ex2(root.left, livello + 1)
    scambi += ex2(root.right, livello + 1)
    return scambi


    ## Scrivi qui il tuo codice

    
# %% 
###################################################################################
if __name__ == '__main__':
    # Scrivi qui i tuoi test
    print('*'*50)
    print('Devi eseguire il grade.py se vuoi debuggare con il grader incorporato.')
    print('Altrimenit puoi inserire qui del codice per testare le tue funzioni ma devi scriverti i casi che vuoi testare')
    print('*'*50)
