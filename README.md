# Fondamenti di Informatica (A.A. 2026/2027)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-In%20sviluppo-brightgreen.svg)]()
[![Repository](https://img.shields.io/badge/GitHub-PERSICO1851-181717?logo=github)](https://github.com/PERSICO1851/Fondamenti-di-informatica-26-27)

Repository contenente il materiale di studio, le soluzioni dei laboratori, gli esercizi tematici, le simulazioni d'esame pratiche con correzione automatica e i cheatsheet per il corso di **Fondamenti di Informatica / Fondamenti di Programmazione** in **Python**.

---

## 📚 Indice

- [Descrizione del Corso](#-descrizione-del-corso)
- [Struttura del Repository](#-struttura-del-repository)
- [Dettaglio dei Moduli](#-dettaglio-dei-moduli)
  - [Laboratori](#laboratori)
  - [Esercizi Tematici](#esercizi-tematici)
  - [Simulazioni d'Esame](#simulazioni-desame)
  - [Cheatsheet](#cheatsheet)
- [Requisiti e Configurazione](#-requisiti-e-configurazione)
- [Come Eseguire i File e i Test](#-come-eseguire-i-file-e-i-test)
- [Autore](#-autore)

---

## 📖 Descrizione del Corso

Il corso introduce ai principi fondamentali dell'informatica e alla programmazione strutturata procedurale in Python. Il percorso didattico copre:
- Tipi di dato base (interi, float, booleani, stringhe) ed espressioni.
- Strutture di controllo condizionali (`if`/`elif`/`else`) e iterative (`for`, `while`).
- Funzioni, passaggio di parametri, visibilità delle variabili e ricorsione.
- Strutture dati sequenziali e associative: liste, tuple, insiemi (`set`) e dizionari (`dict`).
- Tecniche di List, Dict e Set Comprehension.
- Input/Output su file (`.txt`, `.csv`) con gestione delle codifiche.
- Elaborazione di immagini e strutture dati annidate.
- Algoritmi di ricerca, filtro e ordinamento personalizzato.
- Test-driven development, debugging e lettura dei traceback.

---

## 🗂️ Struttura del Repository

```text
Fondamenti 26-27 python/
│
├── Laboratori/
│   ├── laboratiorio 2/                 # Errori, traceback, if/else, cicli, funzioni e stringhe
│   ├── laboratorio3/                   # Test, debugging, manipolazione stringhe e liste + notebook docente
│   ├── Laboratorio 4/                  # Tuple, insiemi, liste, dizionari e algoritmi di ordinamento
│   ├── Laboratorio5/                   # Comprehension, frequenze parole e parsing testo
│   ├── Laboratorio06_MZ_studenti/      # Esercitazione di laboratorio 6
│   └── Laboratorio7_ricorsione_Studenti/ # Esercitazione di laboratorio 7 sulla ricorsione
│
├── Esercizi_Tematici/
│   ├── 05-dizionari/                   # Esercizi svolti, tracce e soluzioni sui dizionari
│   ├── 06-file/                        # Lettura/scrittura file (.txt, .csv) e cartella ripasso/
│   ├── Raccolta_Esercizi_ricorsione/   # Raccolta di esercizi sulla ricorsione
│   └── Esercizi_Extra/                 # Notebook interattivi su collezioni, cicli e input utente
│
├── Simulazioni/
│   ├── simulazione_1/                  # Simulazione 1 (func1-func6) con grade.py
│   ├── simulazione 2/                  # Simulazione 2 (func4, func5, txt) con grade.py
│   ├── SIM2_11Nov26/                   # Simulazione 2 (sessione 11 Nov 2026)
│   ├── esercizi_prova_simulazione2/    # Prova simulazione 2 (esA, esB) con grade.py
│   ├── esercizi_prova_simulazione2_raw/# Copia vergine per rieseguire la prova simulazione 2
│   ├── esercitazionesim3/              # Esercitazione simulazione 3
│   ├── Prova2_Simulazione3/            # Prova 2 - Simulazione 3
│   ├── 2024-11-15-ACSAI/               # Tema d'esame ACSAI (15/11/2024)
│   ├── 2024-11-16-TEL/                 # Tema d'esame TEL (16/11/2024)
│   ├── 2024-11-27-iac/                 # Tema d'esame IAC (27/11/2024)
│   ├── 2024-11-27-iac_completo/        # Tema d'esame IAC completo (27/11/2024)
│   ├── 2025-02-17-MZ-ACSAI/            # Tema d'esame MZ-ACSAI (17/02/2025)
│   ├── Sim_immaginiACSAI/              # Simulazione su elaborazione immagini (ACSAI)
│   └── Sim_immaginiFDP/                # Simulazione su elaborazione immagini (FDP)
│
├── cheetsheets/
│   └── Cheatsheet_Python_Fondamenti_Lezioni_0-4.docx # Dispensa riassuntiva di sintassi
│
├── grade.csv                           # Registro valutazioni dei test
└── README.md                           # Questo file
```

---

## 📌 Dettaglio dei Moduli

### Laboratori

I laboratori contengono esercizi pratici organizzati spesso a celle interattive (`# %%`) compatibili con l'estensione Python per **VS Code** o l'editor **Spyder**:

- **Laboratorio 2 (`Laboratori/laboratiorio 2/lab2.py`)**:
  - Analisi e lettura degli errori (*Traceback*).
  - Condizionali ed iterazioni (`somma_cifre`, `bin_str_to_dec`, `cubic_root`, `even_minus_odd`, `check_date`, `strip_spazi`).
- **Laboratorio 3 (`Laboratori/laboratorio3/`)**:
  - Tecniche di test e debug con asserzioni e funzioni di supporto (`check_test`, `print_test`).
  - Manipolazione avanzata di stringhe, liste, sottoliste e slicing + notebook di supporto del docente.
- **Laboratorio 4 (`Laboratori/Laboratorio 4/lab4.py`)**:
  - Strutture dati: tuple, insiemi e dizionari (`dict`).
  - Funzioni di intersezione, aggregazione, conteggio frequenze e ordinamento.
- **Laboratorio 5 (`Laboratori/Laboratorio5/`)**:
  - List & Dict Comprehension applicate a filtri e trasformazioni.
  - Pulizia del testo da caratteri non alfanumerici e calcolo di frequenze di parole (`word_frequency`).
- **Laboratorio 6 (`Laboratori/Laboratorio06_MZ_studenti/`)**:
  - Esercitazione pratica di laboratorio 6.
- **Laboratorio 7 (`Laboratori/Laboratorio7_ricorsione_Studenti/`)**:
  - Esercitazione pratica di laboratorio 7 dedicata alla ricorsione.

### Esercizi Tematici

- **05 - Dizionari (`Esercizi_Tematici/05-dizionari/`)**:
  - Manipolazione avanzata di mappe chiave-valore: raggruppamenti, inversioni, aggregazioni e conteggi (`esercizi_persico.py`, `esercizi_raw.py`, `soluzioni.py`, `soluzioni_alt.py`).
- **06 - File e I/O (`Esercizi_Tematici/06-file/`)**:
  - Lettura (`r`) e scrittura (`w`, `a`) con `with`, elaborazione di file `.txt` e `.csv`, più cartella `ripasso/`.
- **Ricorsione (`Esercizi_Tematici/Raccolta_Esercizi_ricorsione/`)**:
  - Raccolta dedicata di esercizi sulla programmazione ricorsiva.
- **Esercizi Extra (`Esercizi_Tematici/Esercizi_Extra/`)**:
  - Notebook Jupyter (`esercizi.ipynb`) con problemi progressivi su collezioni, cicli e input utente.

### Simulazioni d'Esame

La cartella `Simulazioni/` raccoglie le simulazioni d'esame e i temi passati con correzione automatica (`grade.py` / `testlib.py`). Ogni esercitazione include anche una copia pulita `program.vuoto.py` (priva delle soluzioni) per poter rieseguire gli esercizi da zero:

- **Simulazioni del corso**: `simulazione_1/`, `simulazione 2/`, `SIM2_11Nov26/`, `esercizi_prova_simulazione2/` (con copia pulita `esercizi_prova_simulazione2_raw/`), `esercitazionesim3/`, `Prova2_Simulazione3/`.
- **Temi d'esame passati**: `2024-11-15-ACSAI/`, `2024-11-16-TEL/`, `2024-11-27-iac/`, `2024-11-27-iac_completo/`, `2025-02-17-MZ-ACSAI/`.
- **Simulazioni su immagini**: `Sim_immaginiACSAI/`, `Sim_immaginiFDP/`.

### Cheatsheet

- **`cheetsheets/Cheatsheet_Python_Fondamenti_Lezioni_0-4.docx`**:
  - Guida rapida di riferimento per la sintassi essenziale di Python, operatori logici e matematici, metodi delle stringhe e collezioni.

---

## 💻 Requisiti e Configurazione

- **Python 3.10 o superiore** (consigliato Python 3.11 / 3.12 / 3.13).
- **Editor consigliato**:
  - [Visual Studio Code](https://code.visualstudio.com/) con estensioni *Python* (`ms-python.python`) e *Jupyter* (`ms-toolsai.jupyter`).
  - Oppure [Spyder IDE](https://www.spyder-ide.org/) / [PyCharm](https://www.jetbrains.com/pycharm/).

---

## 🚀 Come Eseguire i File e i Test

### Esecuzione degli Script e Laboratori

```bash
# Esempio per Laboratorio 2
python3 "Laboratori/laboratiorio 2/lab2.py"

# Esempio per Laboratorio 5
cd Laboratori/Laboratorio5
python3 Laboratorio05.py

# Esempio per il modulo Dizionari
python3 Esercizi_Tematici/05-dizionari/esercizi_persico.py
```

Nei file con suddivisione a celle (`# %%`), è possibile aprire il file in VS Code o Spyder ed eseguire singole celle con `Shift + Enter` o **Run Cell**.

### Esecuzione dei Test delle Simulazioni

```bash
# Esempio: Simulazione 1
cd Simulazioni/simulazione_1
python3 grade.py
```

Il correttore assegnerà i punteggi per ogni test superato e aggiornerà il rispettivo file `grade.csv`.

### Apertura dei Notebook Jupyter

```bash
jupyter notebook Esercizi_Tematici/Esercizi_Extra/1/esercizi.ipynb
```

*(In alternativa, aprire il file `.ipynb` direttamente all'interno di VS Code).*

---

## 👤 Autore

- **Vincenzo Persico** - [PERSICO1851](https://github.com/PERSICO1851)
