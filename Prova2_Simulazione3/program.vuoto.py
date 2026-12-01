#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# type: ignore

"""
#####################    ISTRUZIONI PER LA SIMULAZIONE.  ####################

PRIMA DI TUTTO:
    Rinomina questo file in program.py.
    Assegna le seguenti variabili con il tuo
    NOME, COGNOME, NUMERO DI MATRICOLA

Aggiungi le tue implementazioni delle funzioni descritte sotto.
Per ottenere il punteggio, esegui il file grade.py contenuto nella cartella.
Per superare la simulazione, è sufficiente ottenere un punteggio maggiore o uguale a 18.
"""

nome      = "NOME"
cognome   = "COGNOME"
matricola = "MATRICOLA"

# NOTA: NON importate altre librerie

################################################################################
################################################################################
################################################################################
################################################################################

# %% ----------------------------------- FUNC1 ------------------------- #
""" func1: 5 punti

Definisci una funzione func1(img_in) che prende in input
una stringa contenente il percorso di un file con un'immagine in
formato PNG.
La funzione deve restituire il numero di pixel dell'immagine
il cui canale verde è strettamente maggiore sia del canale rosso
sia del canale blu.
Per leggere le immagini devi usare la funzione load del
modulo "images" visto a lezione.
"""

import images

def func1(img_in):
    pass
    # inserisci qui il tuo codice

#print(func1("func1/img4_in.png"))

# %% ----------------------------------- FUNC2 ------------------------- #
""" func2: 7 punti

Definisci una funzione func2(img_in, img_out, val) che, dato il
percorso di un file (img_in) contenente un'immagine PNG, genera
un'altra immagine (salvata nel file img_out) ottenuta sottraendo
il valore val al canale ROSSO di ogni pixel.
Se il risultato della sottrazione è negativo, il canale rosso
del pixel diventa 0 (saturazione, NON si usa il modulo).
I canali verde e blu non vengono modificati.

La funzione deve restituire il numero di pixel per i quali il canale
rosso originale è strettamente minore di val (cioè i pixel saturati).

Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.
"""

import images

def func2(img_in, img_out, val):
    pass
    # inserisci qui il tuo codice

# %% ----------------------------------- FUNC3 ------------------------- #
""" func3: 10 punti

Definisci una funzione func3(input_pngfile) che prende in input
il percorso di un file contenente un'immagine in formato PNG.
L'immagine contiene solo pixel bianchi (255, 255, 255) e neri (0, 0, 0).

Due pixel bianchi appartengono alla stessa regione se sono adiacenti
in orizzontale o in verticale (le adiacenze diagonali NON contano).
Una regione è un insieme di pixel bianchi connessi tra loro
(anche attraverso altri pixel della regione).

La funzione deve restituire una lista di tuple (area, xmin, ymin, xmax, ymax),
una per ogni regione, dove:
    - area è il numero di pixel della regione;
    - xmin, ymin, xmax, ymax sono le coordinate del più piccolo rettangolo
      che contiene la regione (x = colonna, y = riga, entrambe a partire da 0).

La lista è ordinata:
    - per area decrescente;
    - in caso di parità, per ymin crescente;
    - in caso di ulteriore parità, per xmin crescente;
    - in caso di ulteriore parità, per xmax crescente;
    - infine, per ymax crescente.

Per leggere le immagini devi usare la funzione load del
modulo "images" visto a lezione.

Per esempio, data l'immagine (x = bianco, . = nero):

 0 1 2 3 4 5
0. . x x . . .
1. . x . . x x
2. . . . . x .
3. x . . . . .

la funzione deve restituire:
[(3, 1, 0, 2, 1), (3, 4, 1, 5, 2), (1, 0, 3, 0, 3)]

Per vedere i casi di test guarda le immagini nella cartella func3/
(image01.png, image02.png, ecc.).
"""

import images


def func3(input_pngfile):
    pass
    # inserisci qui il tuo codice


# %% ----------------------------------- FUNC4 ------------------------- #
''' func4: 8 punti

Definisci una funzione func4(input_file_name, output_file_name) che prende in input
il percorso di un'immagine RGB (input_file_name) e il percorso dell'immagine
di output (output_file_name).

Un pixel si dice "interno" se soddisfa entrambe le condizioni:
    1. non è nero, cioè il suo colore è diverso da (0, 0, 0);
    2. i suoi 4 vicini (sopra, sotto, a sinistra e a destra) esistono
       nell'immagine e non sono neri.
I pixel sul bordo dell'immagine non sono mai interni.
I vicini vanno letti dall'immagine originale, non da quella modificata.

La funzione:
    - colora di rosso (255, 0, 0) tutti i pixel interni nell'immagine di output;
    - lascia invariati tutti gli altri pixel;
    - restituisce il numero di pixel interni.

Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.

Per esempio, se . rappresenta un pixel nero e * un pixel non nero, data l'immagine:

..*..
.***.
*****
.***.
..*..

La funzione restituisce 5 e salva l'immagine (R = pixel colorato di rosso):

..*..
.*R*.
*RRR*
.*R*.
..*..
'''

import images

def func4(input_file_name, output_file_name):
    pass
    # inserisci qui il tuo codice

#
