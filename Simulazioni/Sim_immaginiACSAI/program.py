#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# type: ignore

"""
#####################    ISTRUZIONI PER LA SIMULAZIONE.  ####################

PRIMA DI TUTTO:
    Assegna le seguenti variabili con il tuo
    NOME, COGNOME, NUMERO DI MATRICOLA

Aggiungi le tue implementazioni delle funzioni descritte sotto.
Per ottenere il punteggio, esegui il file grade.py contenuto nella cartella.
Per superare la simulazione, è sufficiente ottenere un punteggio maggiore o uguale a 18
(15 per gli studenti con DSA).
"""

nome      = "VINCENZO"
cognome   = "SEIFiEF"
matricola = "3482750050"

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
La funzione deve restituire il numero di pixel nell'immagine
il cui canale rosso è strettamente maggiore di 150 e il canale blu strettamente minore di 100.
Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.
"""

import images

def func1(img_in):
    img = images.load(img_in)
    numero = 0
    for riga in img:
        for pixel in riga:
            R,G,B = pixel
            if R > 150 and B < 100:
                numero += 1
    return numero
    # inserisci qui il tuo codice

print(func1("func1/img4_in.png"))

# %% ----------------------------------- FUNC2 ------------------------- #
""" func2: 7 punti

Definisci una funzione func2(img_in, img_out, val) che, 
dato il percorso di un file (img_in) contenente
un'immagine, genera un'altra immagine ottenuta incrementando il canale blu 
dell'immagine di input del parametro val.
Se il risultato dell'incremento supera 255, verrà applicato il modulo
per riportarlo nuovamente nell'intervallo [0, 255]. Per esempio, 240+100 -> 85.
L'immagine risultante viene salvata nel file il cui percorso è in img_out.
La funzione restituisce il numero di pixel il cui canale blu
ha superato 255.
Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.
"""

import images

def func2(img_in, img_out, val):
    img = images.load(img_in)
    H,W = len(img),len(img[0])
    blu = 0

    for y in range(H):
        for x in range(W):
            R,G,B = img[y][x]
            if val + B > 255:
                B = (val + B) % 256
                blu += 1
            else:
                B = val + B
            img[y][x] = R,G,B

    images.save(img,img_out)

    return blu
    # inserisci qui il tuo codice

# %% ----------------------------------- FUNC3 ------------------------- #
""" func3: 10 punti

Definisci una funzione func3(input_pngfile) che prende in input
il percorso di un file contenente un'immagine in formato PNG.
L'immagine contiene solo pixel neri e bianchi.
La funzione deve individuare tutti i segmenti orizzontali o verticali bianchi
e restituirli come una lista di tuple:
    ('H', y, xstart, xend) se il segmento è orizzontale
    ('V', x, ystart, yend) se il segmento è verticale
- dove y/x      (2° valore) è la coordinata Y/X del primo pixel del segmento, (a seconda della direzione)
- xstart/ystart (3° valore) è la coordinata X/Y del primo pixel, 
- xend/yend     (4° valore) è la coordinata X/Y dell'ultimo pixel del segmento.
La lista è ordinata 
    - in ordine crescente di lunghezza, 
    - in caso di parità in ordine decrescente di x/y           (2° valore)
    - in caso di parità in ordine decrescente di xstart/ystart (3° valore)
    - in caso di parità in ordine decrescente di xend/yend     (4° valore)

Ogni segmento è lungo almeno 2 pixel.

Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.

Per esempio, data l'immagine:

 0 1 2 3 4 5
0. . . . . .
1. . . x x x
2. . x . . .
3. . x . . .
4. . . . . .
5x x x x x x

dove . è un pixel nero e x è un pixel bianco, la funzione deve restituire:
[('V', 2, 2, 3), ('H', 1, 3, 5), ('H', 5, 0, 5)].
    ('H', y, xstart, xend) se il segmento è orizzontale
    ('V', x, ystart, yend) se il segmento è verticale
Per vedere i casi di test guarda le immagini in func3/image01.png ecc.
La lista è ordinata 
    - in ordine crescente di lunghezza, 
    - in caso di parità in ordine decrescente di x/y           (2° valore)
    - in caso di parità in ordine decrescente di xstart/ystart (3° valore)
    - in caso di parità in ordine decrescente di xend/yend     (4° valore)
"""

import images


def func3(input_pngfile):
    img = images.load(input_pngfile)
    H,W = len(img),len(img[0])
    img_bool = [[False for i in range(W)] for _ in range(H)]
    lista_punti = []

    for y in range(H):
        for x in range(W):
            if img[y][x] == (255,255,255) and img_bool[y][x] != True:
                img_bool[y][x] = True
                if y + 1 < H and img[y+1][x] == (255,255,255):
                    type = "V"
                    yfinale = y
                    ystart = y
                    while yfinale + 1 < H and img[yfinale+1][x] == (255,255,255):
                        yfinale += 1
                        img_bool[yfinale][x] = True
                    lista_punti.append((type,x,ystart,yfinale))

                elif x + 1 < W and img[y][x+1] == (255,255,255):
                    type = "H"
                    xstart = x
                    xfinale = x
                    while xfinale + 1  < W and img[y][xfinale+1] == (255,255,255):
                        xfinale += 1
                        img_bool[y][xfinale] = True
                    lista_punti.append((type,y,xstart,xfinale))


    return sorted(lista_punti,key=lambda x:(x[3]-x[2]+1,-x[1],-x[2],-x[3]))
    # inserisci qui il tuo codice




# %% ----------------------------------- FUNC4 ------------------------- #
''' func4: 8 punti

Definisci una funzione func4 che prende in input il percorso di un'immagine RGB
`input_file_name`.
La funzione conta e restituisce il numero di pixel non-neri dell'immagine che sono
preceduti e seguiti da pixel neri (cioè, dato un pixel P,
esiste un pixel nero che lo precede e uno che lo segue) sia in orizzontale che in verticale.
Se il pixel non-nero è sul bordo dell'immagine si assume che il bordo da quella parte sia nero.
Inoltre, la funzione crea e salva un'immagine RGB con la stessa larghezza e altezza
dell'immagine di input, nella quale vengono copiati solo i pixel conteggiati.
Per leggere/salvare le immagini devi usare le funzioni load/save del
modulo "images" visto a lezione.

Per esempio, se . rappresenta un pixel nero e * rappresenta
un pixel non-nero, data l'immagine:

..*...*
*..*...
.*..**.
.....*.
*...**.

La funzione restituisce 6 e salva l'immagine:

..*...*
*..*...
.*.....
.......
*......
'''

import images

def func4(input_file_name, output_file_name):
    pass
    # inserisci qui il tuo codice

#