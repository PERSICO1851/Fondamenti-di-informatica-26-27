# -*- coding: utf-8 -*-
import testlib
from testlib import my_print, COL, check_expected

import isrecursive 
import program

################################################################################
# ------- THE SOURCE CODE FROM THIS POINT FORWARD IS FOR TESTING ONLY -------- #
# ----- The use of the following functions in your program is forbidden ------ #
# ---------------------------------------------------------------------------- #
# --- IL CODICE SORGENTE DI SEGUITO È ESCLUSIVAMENTE PER EFFETTUARE I TEST --- #
# ------- L'uso delle funzioni seguenti nel vostro programma è vietato --------#
################################################################################
# %% ---------------------- DEBUG VARIABLE -------------------
# DEBUG = True    # with    stack trace of errors
DEBUG = False   # without stack trace of errors

#############################################################################
# %% ---------------------- TEST SECTION -------------------
#############################################################################

def test_personal_data_entry(run=True):
    if 'name' in program.__dict__:
        assert program.name       != 'NAME', f"{COL['YELLOW']}ERROR: Please assign the 'name' variable with YOUR NAME in program.py{COL['RST']}"
        assert program.surname    != 'SURNAME', f"{COL['YELLOW']}ERROR: Please assign the 'surname' variable with YOUR SURNAME in program.py{COL['RST']}"
        assert program.student_id != 'MATRICULATION NUMBER', f"{COL['YELLOW']}ERROR: Please assign the 'student_id' variable with YOUR MATRICULATION NUMBER in program.py{COL['RST']}"
        print(f'{COL["GREEN"]}Student info: {program.name} {program.surname} {program.student_id}{COL["RST"]}')
    else:
        assert program.nome      != 'NOME', f"{COL['YELLOW']}ERRORE: Indica il tuo NOME in program.py{COL['RST']}"
        assert program.cognome   != 'COGNOME', f"{COL['YELLOW']}ERRORE: Indica il tuo COGNOME in program.py{COL['RST']}"
        assert program.matricola != 'MATRICOLA', f"{COL['YELLOW']}ERRORE: Indica il tuo NUMERO DI MATRICOLA in program.py{COL['RST']}"
        print(f'{COL["GREEN"]}Informazioni studente: {program.nome} {program.cognome} {program.matricola}{COL["RST"]}')
    return 1e-9


###########################################################################################################################

def do_func1_tests(ID, expected):
    input_filename  = f'txt/in_0{ID}.txt'
    res = program.func1(input_filename)
    testlib.checkList(res, expected)
    return 1.5

def test_func1_1():
    ID = 1
    expected = ['bat', 'car', 'cat', 'condor', 'rat']
    return do_func1_tests(ID, expected)

def test_func1_2():
    ID = 2
    expected = ['57h9ai49', '5pg3d11t4', '6yvbo', '790qi', '7gbe', '7h3m6c73', '7od842m3m', '8s3bc44j5', 'absurdly', 'actuator', 'anus', 'aqdb8ih1', 'defectors', 'disadvantage', 'doormen', 'expected', 'h4f5b', 'j5c739fit', 'vmn', 'wa39fitb']
    return do_func1_tests(ID, expected)

def test_func1_3():
    ID = 3
    expected = ['adduced', 'analytics', 'crapshooter', 'decreer', 'deprivations', 'develops', 'drastic', 'establishes', 'griding', 'humanistic', 'lubricative', 'noggins', 'noggins😌😌', 'overtire', 'panoramic', 'penthouses', 'percolating', 'supportability', 'tachometer', 'unharvested', 'wintertime']
    return do_func1_tests(ID, expected)

def test_func1_4():
    ID = 4
    expected = ['"', '",', '"a', '"non', '"o', '"or', '"poeta,', '"qual', '"se', "'l", "'mpedisce", "'mpediva", "'n", "'ncontro,", "'nferno,", "'nvidia", ',', 'a', 'abbandonai.', 'acciò', 'acquista,', 'affannata', 'ahi', 'aiutami', 'al', 'alighieri', 'allor', 'alto,', 'altri', 'altro', 'altrui', 'amara', 'ambedui.', 'amore', 'ancor', 'ancora,', 'anima', 'animali', 'antichi', 'anzi', 'aspra', 'augusto', 'autore;', 'basso', 'basso.', 'beate', 'belle;', 'bello', 'ben', 'bene', 'bestia', 'bestia,', 'brame', 'bramosa', 'bugiardi.', 'buono', 'caccerà', 'cagion', 'cagione', 'calle.', 'cammilla,', 'cammin', 'cammino,', 'campar', 'cantai', 'canto', 'carca', 'cercar', 'certo!".', "ch'a", "ch'ancor", "ch'ella", "ch'eran", "ch'i'", "ch'io", "ch'uscia", "ch'è", "ch'èi", 'che', 'che,', 'chi', 'ché', 'ciascun', 'ciberà', 'città', 'ciò', 'colle', 'color', 'colui', "com'i'", 'combusto.', 'come', 'cominciar', 'commedia', 'compunto,', 'con', 'conoscesti,', 'contenti', 'contra', 'convien', 'cor', 'corpo', 'cosa', 'cose', 'costui', 'così', 'cotanto', 'coverta;', "cu'", 'cui', "d'anchise", "d'esto", "d'un", 'da', 'dal', 'dante', 'de', "de'", 'degna:', 'del', 'desse', 'di', 'dicesti,', 'dietro.', 'dilettoso', 'dinanzi', 'dio', 'dipartilla.', 'dir', 'diritta', 'dirò', 'discerno', 'diserta,', 'diserto,', 'disperate', 'divina', 'divino', 'doglia.', 'dolce', 'dolenti,', 'dopo', "dov'or", 'dove', 'dritto', 'dura', 'durata', 'dèi', 'e', 'ecco,', 'ed', 'elegge!".', 'empie', 'era', 'esta', 'etterno,', 'eurialo', 'fa', 'face,', 'fai', 'falsi', 'fame', 'fame,', 'famoso', 'farà', 'fatto', 'fece', 'felice', 'feltro', 'feltro.', 'fermo', 'ferute.', 'fia', 'fiera', 'figliuol', 'fin', 'fioco.', 'fiume?",', 'foco,', 'fonte', 'forte', 'fosse', 'fronte.', 'fu', "fu'", 'fugga', 'fuggiva,', 'fui', 'fui,', 'fuor', 'furon', 'fé', 'gaetta', 'genti', 'genti.', 'gioia?".', 'giugne', 'giunto,', 'giusto', 'già', 'grame,', 'gran', 'grande', 'gravezza', 'grida;', 'gridai', 'gride,', 'guardai', 'guata,', 'guida,', 'ha', 'i', 'il', 'ilión', 'impera', 'imperador', 'in', 'inferno', 'inferno:', 'infin', 'io', 'italia', 'iulio', 'ivi', "l'acqua", "l'aere", "l'altezza.", "l'alto", "l'altre", "l'amor", "l'animo", "l'avrà", "l'erta,", "l'ora", "l'uccide;", 'la', 'lago', 'lagrimar', 'largo', 'lascerò', 'lascia', 'lasciò', 'lasso,', 'le', 'legge,', 'leggera', 'lei', 'lei,', 'lena', 'leone.', 'li', 'lo', 'loco', 'loco,', 'lombardi,', 'lonza', 'lui', 'lui,', 'lui:', 'lume', 'lungo', 'lupa,', 'là', "m'apparve", "m'avea", "m'era", "m'ha", 'ma', 'macolato', 'maestro', 'magrezza,', 'mai', 'male', 'malvagia', 'mantoani', 'mattino,', 'me', "me'", 'mena', 'meni', 'mentre', 'mesti".', 'mezzo', 'mi', 'miei', 'mio', 'mio,', 'miserere', 'molte', 'molti', 'molto,', 'montava', 'monte', 'morir', 'morte', 'morte;', 'morì', 'mosse', 'mosse,', 'nacqui', 'natura', 'nazion', 'ne', 'nel', 'niso', 'noia?', 'non', 'nostra', 'notte', 'né', 'occhi', 'od', 'offerto', 'ogne', 'oh', 'ombra', 'omo', 'omo,', "ond'io", 'onde', 'onore', 'onore.', 'oscura', 'ove', 'pace,', 'parea', 'parenti', 'parlar', 'parti', 'partia', 'partire;', 'passai', 'passar', 'passo', 'pasto', 'patria', 'paura', 'paura!', 'peggio,', 'pel', 'pelago', 'pelle', 'peltro,', 'pensier', 'penso', 'per', "perch'i'", 'perché', 'perdei', 'perder', 'perigliosa', 'persona', 'piaggia', 'pianeta', 'piange', 'pien', 'pieta.', 'pietro', 'piè', 'più', 'poco', 'poeta', 'poeti', 'poi', 'polsi".', 'porse', 'porta', 'posato', 'presta', 'pria.', 'prima', 'principio', 'punto', 'quai', 'qual', 'quando', 'quanto', 'quasi', 'quei', 'quel', 'quella', 'quelle', 'quello', 'questa', 'questi', 'questo', 'queta', 'qui', 'quivi', 'rabbiosa', 'raggi', 'regge;', 'regna,', 'retro', 'ria,', 'ribellante', 'richeggio', 'ridir', 'rimessa', 'rimirar', 'rinova', 'ripigneva', 'ripresi', "rispuos'io", 'rispuose', 'rispuosemi:', 'ritornar', 'ritorni', 'ritrovai', 'riva', 'roma', 'rovinava', "s'ammoglia,", "s'attrista;", 'saggio,', 'sali', 'salire,', 'salute', 'san', 'sanza', 'sapienza,', 'saranno', 'sarà', 'sarò', 'scorte.', 'se', "se'", 'seconda', 'seggio:', 'segui,', 'selva', 'selvaggia', 'selvaggio:', 'sembiava', 'sempre', 'si', 'sia', 'sii,', 'silenzio', 'smarrita.', 'so', 'sol', 'solo', 'son', 'sonno', 'sotto', 'spalle', 'spandi', 'speran', 'speranza', 'sperar', 'spiriti', 'stagione;', 'stelle', 'stilo', 'strida,', 'studio', 'sua', 'sub', 'sue', 'suoi', 'superbo', 'sì', 'sù', 'tace.', 'tal', "tant'era", "tant'è", 'tanta', 'tanto', 'tardi,', 'te', "temp'era", 'tempo', 'tenere', 'tenni', 'terminava', 'terra', "test'alta", 'ti', 'tolsi', 'tra', 'trarrotti', 'trattar', 'tremar', 'tremesse.', 'troia,', 'trovai,', 'tu', 'tua', 'tuo', 'turno', "tutt'i", 'tutta', 'tutte', 'udirai', 'umile', 'un', 'una', 'uscito', "v'ho", "v'intrai,", 'vagliami', 'valle', 'vederai', 'vedi', 'vedrai', 'veggia', 'vegna.', 'veltro', 'vene', 'venendomi', 'venire', 'venisse', 'venne', 'verace', 'vergine', 'vergognosa', 'verrà,', 'vestite', 'vi', 'via', 'via,', 'viaggio",', 'vide,', 'vidi', 'villa,', 'virgilio', 'virtute,', 'vissi', 'vista', 'vista,', 'vita', 'viva.', 'viver', 'voglia,', 'volge', 'volontieri', 'volse', 'volsi:', 'volte', 'volto,', 'volume.', 'vorrai', "vuo'", 'vuol', 'vòlto.', 'è']
    return do_func1_tests(ID, expected)


###########################################################################################################################

def do_func2_tests(ID1, expected):
    input_filename  = f'txt/in_0{ID1}.txt'
    res = program.func2(input_filename)
    testlib.check(res, expected)
    return 1.5

def test_func2_1():
    IDa = 1
    expected = 4
    return do_func2_tests(IDa, expected)


def test_func2_2():
    IDa = 2
    expected = 17
    return do_func2_tests(IDa, expected)


def test_func2_3():
    IDa = 3
    expected = 8
    return do_func2_tests(IDa, expected)


def test_func2_4():
    IDa = 4
    expected = 42
    return do_func2_tests(IDa, expected)



###########################################################################################################################

def do_func3_tests(ID, a_list, listi, expected):
    output_filename = f'txt/out_0{ID}.txt'
    expected_filename = f'txt/exp_0{ID}.txt'
    expected_filename2 = f'txt/exp_0{ID}_alt.txt'
    res = program.func3(a_list, listi, output_filename)
    try:  # si prova con il primo file
        testlib.check_text_file(output_filename, expected_filename)
    except AssertionError: # se da errore si prova col secondo
        testlib.check_text_file(output_filename, expected_filename2)
    # se arriva qui vuol dire che almeno uno dei 2 file e' giusto
    if res != expected:
        my_print(f'''{'*'*50}\n[ERROR] Il valore ritornato è sbagliato! / The returned value is incorrect!''')
        my_print(f'''Returned={res}\nexpected={expected}.\n{'*'*50}''')
        return 0
    return 1.5


def test_func3_1():
    ID = 0
    lists = [["monkey", "cat",], ["panda", "alligator"], ["zoo", 'zuu', 'zotero']]
    listi= [[1, 0], [0, 1], [2, 1, 0]]
    expected = 7
    return do_func3_tests(ID, lists, listi, expected)


def test_func3_2():
    ID = 1
    lists = [
        ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew", "kiwi", "lemon"],
        ["red", "orange", "yellow", "green", "blue", "indigo", "violet", "pink", "brown", "black"],
        ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    ]
    listi = [
        [9, 0, 1, 4, 3, 7, 2, 5, 8, 6],
        [3, 2, 6, 4, 9, 5, 1, 0, 8, 7],
        [1, 3, 0, 7, 9, 5, 4, 6, 2, 8]
    ]
    expected = 30
    return do_func3_tests(ID, lists, listi, expected)


def test_func3_3():
    ID = 2
    lists = [
        ["car", "bus", "bike", "train", "plane", "boat"],  # 6 elements
        ["apple", "banana", "cherry", "date"],             # 4 elements
        ["red", "blue", "green", "yellow", "purple"],      # 5 elements
        ["one", "two", "three", "four", "five", "six", "seven"]  # 7 elements
    ]
    listi = [
        [5, 2, 0, 3, 1, 4],  # Permutation for the 6-element list
        [1, 3, 2, 0],        # Permutation for the 4-element list
        [4, 0, 3, 1, 2],     # Permutation for the 5-element list
        [6, 5, 3, 1, 4, 0, 2]  # Permutation for the 7-element list
    ]
    expected = 22
    return do_func3_tests(ID, lists, listi, expected)


def test_func3_4():
    ID = 3
    lists = [
        ["jazz", "rock", "pop", "blues", "classical", "hip-hop", "metal"],  # 7 elements
        ["paris", "london", "rome", "berlin", "madrid"],                   # 5 elements
        ["jupiter", "saturn", "neptune"],                                  # 3 elements
        ["north", "south", "east", "west"]                                 # 4 elements
    ]
    listi = [
        [6, 4, 3, 1, 0, 5, 2],  # Permutation for the 7-element music genre list
        [1, 3, 4, 0, 2],        # Permutation for the 5-element cities list
        [2, 0, 1],              # Permutation for the 3-element planets list
        [3, 1, 2, 0]            # Permutation for the 4-element directions list
    ]
    expected = 19
    return do_func3_tests(ID, lists, listi, expected)


def do_func4_tests(list_A, expected):
    result = program.func4(list_A)
    testlib.checkDict(result, expected)
    return 1.5

###########################################################################################################################

def test_func4_1():
    list_A = [("cat", [7, 3]), ("dog", [1, 4]), ("cat", [2, 7])]
    expected = {'cat': [2, 3, 7], 'dog': [1, 4]}
    return do_func4_tests(list_A, expected)

def test_func4_2():
    list_A = [("cat", [1, 7, 3]), ("dog", [1, 4, 5, 7]), ("cat", [2, 7]), ("bat", [7, 6, 5, 4, 2])]
    expected = {'cat': [1, 2, 3, 7], 'dog': [1, 4, 5, 7], 'bat': [7, 6, 5, 4, 2]}
    return do_func4_tests(list_A, expected)

def test_func4_3():
    list_A = [("cat", [1, 7, 3]), ("dog", [1, 4, 5, 7]), ("cat", [2, 7]), ("bat", [7, 6, 5, 4, 2]),
             ("dog", [1, 5, 4, 7]), ("velociraptor", [0])]
    expected = {'cat': [1, 2, 3, 7], 'dog': [1, 4, 5, 7], 'bat': [7, 6, 5, 4, 2], 'velociraptor': [0]}
    return do_func4_tests(list_A, expected)

def test_func4_4():
    list_A = [("cat", [1]), ("dog", [1]), ("cat", [1]), ("bat", [1]),
             ("dog", [1]), ("velociraptor", [0])]
    expected = {'cat': [1], 'dog': [1], 'bat': [1], 'velociraptor': [0]}
    return do_func4_tests(list_A, expected)


###########################################################################################################################
def do_func5_tests(folderpath, expected):
    if not DEBUG:
        try:
            isrecursive.decorate_module(program)
            res = program.func5(folderpath)
        except isrecursive.RecursionDetectedError:
            pass
        else:
            raise Exception("The program does not employ recursion")
            print('NO RECURSION!!')
        finally:
            isrecursive.undecorate_module(program)
    res = program.func5(folderpath)
    testlib.checkDict(res, expected)
    return 2


def test_func5_1():
    folderpath = "func5/A"
    expected = {'file_paths': ['func5/A/a.txt', 'func5/A/B/b.txt', 'func5/A/C/b.txt', 'func5/A/C/c.txt', 'func5/A/gkfep28.txt', 'func5/A/C/n3ks22.txt', 'func5/A/C/vAe866.png', 'func5/A/3cmi4G3ev.txt', 'func5/A/B/3odd74B.txt', 'func5/A/C/oeaa01c4.bak', 'func5/A/C/e3dd7Ag22.txt'], 'subfolder_paths': ['func5/A/B', 'func5/A/C']}
    return do_func5_tests(folderpath, expected)

def test_func5_2():
    folderpath = "func5/B"
    expected = {'file_paths': ['func5/B/gn9.txt', 'func5/B/gem4.txt', 'func5/B/k5B3.txt', 'func5/B/vjv28.txt', 'func5/B/2kdt437mi.txt', 'func5/B/Ap81l6Cch.txt', 'func5/B/hfc44ba/fm45.txt', 'func5/B/hfc44ba/qm21e714', 'func5/B/DBvt2h4/v1ahd.txt', 'func5/B/hfc44ba/e7md39.txt', 'func5/B/DBvt2h4/yr3ao93533.txt', 'func5/B/DBvt2h4/8q2i3cb/33q.txt', 'func5/B/DBvt2h4/8q2i3cb/qjc.txt', 'func5/B/hfc44ba/4i9bfe1lq32.fde', 'func5/B/hfc44ba/Crfjcl0an56.tqq', 'func5/B/hfc44ba/B7n33lv/65h7.P5f', 'func5/B/DBvt2h4/55i4q73/i5233.txt', 'func5/B/DBvt2h4/5nfhb6adjd/1fe.txt', 'func5/B/DBvt2h4/8q2i3cb/37d4og.txt', 'func5/B/DBvt2h4/8q2i3cb/y4fcG6.txt', 'func5/B/hfc44ba/ummc6eb93/nr3e.awk', 'func5/B/DBvt2h4/55i4q73/5f4oxdfk.txt', 'func5/B/hfc44ba/ummc6eb93/844d9i.txt', 'func5/B/DBvt2h4/8q2i3cb/pebd42g5B.txt', 'func5/B/hfc44ba/ummc6eb93/unjlfaz.2fd', 'func5/B/hfc44ba/B7n33lv/4A6c45gvs4.A3a', 'func5/B/hfc44ba/ummc6eb93/slfiq56hi.a52', 'func5/B/hfc44ba/ummc6eb93/4hcAa25tn4.no2', 'func5/B/DBvt2h4/5nfhb6adjd/55Qbbc5t8m.txt', 'func5/B/hfc44ba/B7n33lv/gl88e642/3f8g.txt', 'func5/B/hfc44ba/B7n33lv/gl88e642/n31gy3n.ter'], 'subfolder_paths': ['func5/B/DBvt2h4', 'func5/B/hfc44ba', 'func5/B/DBvt2h4/55i4q73', 'func5/B/DBvt2h4/8q2i3cb', 'func5/B/hfc44ba/B7n33lv', 'func5/B/hfc44ba/ummc6eb93', 'func5/B/DBvt2h4/5nfhb6adjd', 'func5/B/hfc44ba/B7n33lv/gl88e642']}
    return do_func5_tests(folderpath, expected)


def test_func5_3():
    folderpath = "func5/C"
    expected = {'file_paths': ['func5/C/iuh5.txt', 'func5/C/B/ape.txt', 'func5/C/52e/w642ch', 'func5/C/2o48dgq.txt', 'func5/C/A/d6031a.txt', 'func5/C/B/85bafd.txt', 'func5/C/bhk49r49.txt', 'func5/C/p1u34x59.txt', 'func5/C/A/6f8554w.txt', 'func5/C/B/33h294F.txt', 'func5/C/B/Ch9d4f9.txt', 'func5/C/C/4nd3c32.txt', 'func5/C/439/16c193iw1c', 'func5/C/439/gr7126dt72', 'func5/C/A/r5g/cl9f.ne3', 'func5/C/A/so8j7j3m.txt', 'func5/C/a7u6kcehcm.txt', 'func5/C/A/lwc4z40fq.txt', 'func5/C/A/r5g/Adf3e.2i7', 'func5/C/52e/7ij/5Eskv49e', 'func5/C/52e/8ee7r85x45ef', 'func5/C/A/iahvg9mD9f.txt', 'func5/C/52e/7ij/gB2g30j3y', 'func5/C/A/r5g/14kn9hm.fd4', 'func5/C/C/9n5/7dlxd5r.png', 'func5/C/A/r5g/74p52jhs.txt', 'func5/C/4q5ni/4l2bcb85s.25c', 'func5/C/52e/7ij/cbh1513m823', 'func5/C/4q5ni/5bh9l253bc.txt', 'func5/C/4q5ni/q5251as862.txt', 'func5/C/52e/7ij/5B5dc57wl410', 'func5/C/A/a9fa5r54ol/jfn.txt', 'func5/C/A/a9fa5r54ol/inr6.txt', 'func5/C/A/r5g/d501/w6i37c.txt', 'func5/C/A/v9gdti5xl/gb47e8xei', 'func5/C/439/53d23yd/092l53.txt', 'func5/C/A/r5g/d501/39e446o.s90', 'func5/C/C/9n5/22zi524j/cj44.txt', 'func5/C/439/53d23yd/fcni3lmddeab', 'func5/C/B/p3zt345614/d4544k3.3dd', 'func5/C/C/9n5/22zi524j/98469.txt', 'func5/C/A/r5g/d501/14rek36of8.6e7', 'func5/C/A/r5g/d501/tew8/6e1353.er3', 'func5/C/C/9n5/22zi524j/mns3257.hhi', 'func5/C/C/9n5/22zi524j/j3y9nlh7.e2m', 'func5/C/C/9n5/22zi524j/u2g/m068.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/yoh.txt', 'func5/C/A/r5g/d501/tew8/l6j933qj.txt', 'func5/C/B/p3zt345614/7j30i/6hmre.txt', 'func5/C/C/9n5/22zi524j/u2g/my1fc.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/4lok.txt', 'func5/C/A/r5g/d501/tew8/55gf44mmh.vlq', 'func5/C/A/r5g/d501/tew8/m5o3obg77.56j', 'func5/C/B/p3zt345614/7j30i/f59a2l.txt', 'func5/C/C/9n5/22zi524j/Ejclmg3v24.Mok', 'func5/C/C/9n5/22zi524j/u2g/a3h29s.ke5', 'func5/C/B/p3zt345614/17nt/r0p8p5oe.txt', 'func5/C/C/9n5/22zi524j/u2g/k2se7oh.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/5lo3sa.txt', 'func5/C/A/r5g/d501/tew8/4tA4ca3g81k.txt', 'func5/C/C/9n5/22zi524j/1iha5/t9975l.3fd', 'func5/C/B/p3zt345614/17nt/b2hKgkbrqn.png', 'func5/C/B/p3zt345614/ei9ej73p/523hn6.txt', 'func5/C/C/9n5/22zi524j/1iha5/nk7460q.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/1bqeb8/m685c.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/p2q8/3gjbyrib.txt'], 'subfolder_paths': ['func5/C/A', 'func5/C/B', 'func5/C/C', 'func5/C/439', 'func5/C/52e', 'func5/C/4q5ni', 'func5/C/A/r5g', 'func5/C/C/9n5', 'func5/C/52e/7ij', 'func5/C/A/r5g/d501', 'func5/C/439/53d23yd', 'func5/C/A/v9gdti5xl', 'func5/C/A/a9fa5r54ol', 'func5/C/B/p3zt345614', 'func5/C/C/9n5/22zi524j', 'func5/C/A/r5g/d501/tew8', 'func5/C/B/p3zt345614/17nt', 'func5/C/B/p3zt345614/7j30i', 'func5/C/C/9n5/22zi524j/u2g', 'func5/C/A/a9fa5r54ol/9dlnpni', 'func5/C/C/9n5/22zi524j/1iha5', 'func5/C/B/p3zt345614/ei9ej73p', 'func5/C/A/a9fa5r54ol/9dlnpni/p2q8', 'func5/C/A/a9fa5r54ol/9dlnpni/1bqeb8']}
    return do_func5_tests(folderpath, expected)

def test_func5_4():
    folderpath = "func5"
    expected = {'file_paths': ['func5/A/a.txt', 'func5/A/B/b.txt', 'func5/A/C/b.txt', 'func5/A/C/c.txt', 'func5/B/gn9.txt', 'func5/B/gem4.txt', 'func5/B/k5B3.txt', 'func5/C/iuh5.txt', 'func5/B/vjv28.txt', 'func5/C/B/ape.txt', 'func5/C/52e/w642ch', 'func5/A/gkfep28.txt', 'func5/C/2o48dgq.txt', 'func5/A/C/n3ks22.txt', 'func5/A/C/vAe866.png', 'func5/C/A/d6031a.txt', 'func5/C/B/85bafd.txt', 'func5/C/bhk49r49.txt', 'func5/C/p1u34x59.txt', 'func5/A/3cmi4G3ev.txt', 'func5/A/B/3odd74B.txt', 'func5/B/2kdt437mi.txt', 'func5/B/Ap81l6Cch.txt', 'func5/C/A/6f8554w.txt', 'func5/C/B/33h294F.txt', 'func5/C/B/Ch9d4f9.txt', 'func5/C/C/4nd3c32.txt', 'func5/A/C/oeaa01c4.bak', 'func5/C/439/16c193iw1c', 'func5/C/439/gr7126dt72', 'func5/C/A/r5g/cl9f.ne3', 'func5/C/A/so8j7j3m.txt', 'func5/C/a7u6kcehcm.txt', 'func5/A/C/e3dd7Ag22.txt', 'func5/C/A/lwc4z40fq.txt', 'func5/C/A/r5g/Adf3e.2i7', 'func5/B/hfc44ba/fm45.txt', 'func5/B/hfc44ba/qm21e714', 'func5/C/52e/7ij/5Eskv49e', 'func5/C/52e/8ee7r85x45ef', 'func5/C/A/iahvg9mD9f.txt', 'func5/B/DBvt2h4/v1ahd.txt', 'func5/C/52e/7ij/gB2g30j3y', 'func5/C/A/r5g/14kn9hm.fd4', 'func5/C/C/9n5/7dlxd5r.png', 'func5/B/hfc44ba/e7md39.txt', 'func5/C/A/r5g/74p52jhs.txt', 'func5/C/4q5ni/4l2bcb85s.25c', 'func5/C/52e/7ij/cbh1513m823', 'func5/C/4q5ni/5bh9l253bc.txt', 'func5/C/4q5ni/q5251as862.txt', 'func5/C/52e/7ij/5B5dc57wl410', 'func5/C/A/a9fa5r54ol/jfn.txt', 'func5/C/A/a9fa5r54ol/inr6.txt', 'func5/C/A/r5g/d501/w6i37c.txt', 'func5/C/A/v9gdti5xl/gb47e8xei', 'func5/B/DBvt2h4/yr3ao93533.txt', 'func5/C/439/53d23yd/092l53.txt', 'func5/C/A/r5g/d501/39e446o.s90', 'func5/B/DBvt2h4/8q2i3cb/33q.txt', 'func5/B/DBvt2h4/8q2i3cb/qjc.txt', 'func5/B/hfc44ba/4i9bfe1lq32.fde', 'func5/B/hfc44ba/Crfjcl0an56.tqq', 'func5/C/C/9n5/22zi524j/cj44.txt', 'func5/B/hfc44ba/B7n33lv/65h7.P5f', 'func5/C/439/53d23yd/fcni3lmddeab', 'func5/C/B/p3zt345614/d4544k3.3dd', 'func5/C/C/9n5/22zi524j/98469.txt', 'func5/B/DBvt2h4/55i4q73/i5233.txt', 'func5/C/A/r5g/d501/14rek36of8.6e7', 'func5/B/DBvt2h4/5nfhb6adjd/1fe.txt', 'func5/B/DBvt2h4/8q2i3cb/37d4og.txt', 'func5/B/DBvt2h4/8q2i3cb/y4fcG6.txt', 'func5/B/hfc44ba/ummc6eb93/nr3e.awk', 'func5/C/A/r5g/d501/tew8/6e1353.er3', 'func5/C/C/9n5/22zi524j/mns3257.hhi', 'func5/C/C/9n5/22zi524j/j3y9nlh7.e2m', 'func5/C/C/9n5/22zi524j/u2g/m068.txt', 'func5/B/DBvt2h4/55i4q73/5f4oxdfk.txt', 'func5/B/hfc44ba/ummc6eb93/844d9i.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/yoh.txt', 'func5/C/A/r5g/d501/tew8/l6j933qj.txt', 'func5/C/B/p3zt345614/7j30i/6hmre.txt', 'func5/C/C/9n5/22zi524j/u2g/my1fc.txt', 'func5/B/DBvt2h4/8q2i3cb/pebd42g5B.txt', 'func5/B/hfc44ba/ummc6eb93/unjlfaz.2fd', 'func5/C/A/a9fa5r54ol/9dlnpni/4lok.txt', 'func5/C/A/r5g/d501/tew8/55gf44mmh.vlq', 'func5/C/A/r5g/d501/tew8/m5o3obg77.56j', 'func5/C/B/p3zt345614/7j30i/f59a2l.txt', 'func5/C/C/9n5/22zi524j/Ejclmg3v24.Mok', 'func5/C/C/9n5/22zi524j/u2g/a3h29s.ke5', 'func5/B/hfc44ba/B7n33lv/4A6c45gvs4.A3a', 'func5/C/B/p3zt345614/17nt/r0p8p5oe.txt', 'func5/C/C/9n5/22zi524j/u2g/k2se7oh.txt', 'func5/B/hfc44ba/ummc6eb93/slfiq56hi.a52', 'func5/C/A/a9fa5r54ol/9dlnpni/5lo3sa.txt', 'func5/C/A/r5g/d501/tew8/4tA4ca3g81k.txt', 'func5/C/C/9n5/22zi524j/1iha5/t9975l.3fd', 'func5/B/hfc44ba/ummc6eb93/4hcAa25tn4.no2', 'func5/C/B/p3zt345614/17nt/b2hKgkbrqn.png', 'func5/C/B/p3zt345614/ei9ej73p/523hn6.txt', 'func5/C/C/9n5/22zi524j/1iha5/nk7460q.txt', 'func5/B/DBvt2h4/5nfhb6adjd/55Qbbc5t8m.txt', 'func5/B/hfc44ba/B7n33lv/gl88e642/3f8g.txt', 'func5/B/hfc44ba/B7n33lv/gl88e642/n31gy3n.ter', 'func5/C/A/a9fa5r54ol/9dlnpni/1bqeb8/m685c.txt', 'func5/C/A/a9fa5r54ol/9dlnpni/p2q8/3gjbyrib.txt'], 'subfolder_paths': ['func5/A', 'func5/B', 'func5/C', 'func5/A/B', 'func5/A/C', 'func5/C/A', 'func5/C/B', 'func5/C/C', 'func5/C/439', 'func5/C/52e', 'func5/C/4q5ni', 'func5/C/A/r5g', 'func5/C/C/9n5', 'func5/B/DBvt2h4', 'func5/B/hfc44ba', 'func5/C/52e/7ij', 'func5/C/A/r5g/d501', 'func5/C/439/53d23yd', 'func5/C/A/v9gdti5xl', 'func5/C/A/a9fa5r54ol', 'func5/C/B/p3zt345614', 'func5/C/C/9n5/22zi524j', 'func5/B/DBvt2h4/55i4q73', 'func5/B/DBvt2h4/8q2i3cb', 'func5/B/hfc44ba/B7n33lv', 'func5/C/A/r5g/d501/tew8', 'func5/B/hfc44ba/ummc6eb93', 'func5/C/B/p3zt345614/17nt', 'func5/B/DBvt2h4/5nfhb6adjd', 'func5/C/B/p3zt345614/7j30i', 'func5/C/C/9n5/22zi524j/u2g', 'func5/C/A/a9fa5r54ol/9dlnpni', 'func5/C/C/9n5/22zi524j/1iha5', 'func5/C/B/p3zt345614/ei9ej73p', 'func5/B/hfc44ba/B7n33lv/gl88e642', 'func5/C/A/a9fa5r54ol/9dlnpni/p2q8', 'func5/C/A/a9fa5r54ol/9dlnpni/1bqeb8']}
    return do_func5_tests(folderpath, expected)


tests = [
    # TO DISABLE SOME OF THE TESTS, comment any of the following entries
    # PER DISATTIVARE ALCUNI TEST, commentare gli elementi seguenti
    test_func1_1 ,  test_func1_2, test_func1_3, test_func1_4, # OK 6
    test_func2_1,  test_func2_2, test_func2_3, test_func2_4, # OK 6
    test_func3_1,  test_func3_2, test_func3_3, test_func3_4, # OK 6
    test_func4_1, test_func4_2, test_func4_3,  test_func4_4,# OK 6
    test_func5_1, test_func5_2, test_func5_3, test_func5_4,
    test_personal_data_entry,
]

if __name__ == '__main__':
    import sys
    if test_personal_data_entry() < 0:
        print(f"{COL['RED']}PERSONAL INFO MISSING. PLEASE FILL THE INITIAL VARS WITH YOUR NAME SURNAME AND STUDENT_ID{COL['RST']}")
        sys.exit()
    check_expected()
    testlib.runtests(tests,
                     verbose=True,
                     logfile='grade.csv',
                     stack_trace=DEBUG)
    if 'matricola' in program.__dict__:
        print(f"{COL['GREEN']}Nome: {program.nome}\nCognome: {program.cognome}\nMatricola: {program.matricola}{COL['RST']}")
    elif 'student_id' in program.__dict__:
        print(f"{COL['GREEN']}Name: {program.name}\nSurname: {program.surname}\nStudentID: {program.student_id}{COL['RST']}")
    else:
        print('we should not arrive here the  matricola/student ID variable is not present in program.py')
################################################################################
