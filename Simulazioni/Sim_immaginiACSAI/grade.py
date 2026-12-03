# -*- coding: utf-8 -*-
import testlib, os
from testlib import my_print, COL, check_expected

import program
import images

################################################################################
# ------- THE SOURCE CODE FROM THIS POINT FORWARD IS FOR TESTING ONLY -------- #
# ----- The use of the following functions in your program is forbidden ------ #
# ---------------------------------------------------------------------------- #
# --- IL CODICE SORGENTE DI SEGUITO È ESCLUSIVAMENTE PER EFFETTUARE I TEST --- #
# ------- L'uso delle funzioni seguenti nel vostro programma è vietato --------#
################################################################################
# %% ---------------------- DEBUG VARIABLE -------------------
DEBUG = False   # without stack trace of errors
DEBUG = True    # with    stack trace of errors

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


# %% ----------------------------------- FUNC1 ------------------------- #


def do_test_func1(ID, expected):
    img_in = f'func1/img{ID}_in.png'
    img_out = f'func1/img{ID}_out.png'
    img_exp = f'func1/img{ID}_exp.png'
    # remove the previous image each time if it is there
    if os.path.exists(img_out):
        os.remove(img_out)
    # now run

    res = program.func1(img_in)
    if res == None:
        raise testlib.NotImplemented
    testlib.check_val(res, expected)
    return 5/4


def test_func1_1():
    '''
    imagefile = func4/img1_in.png
    '''
    ID = 1
    expected = 256*256
    return do_test_func1(ID, expected)


def test_func1_2():
    '''
    imagefile = func4/img2_in.png
    '''
    ID = 2
    expected = 2
    return do_test_func1(ID, expected)

def test_func1_3():
    '''
    imagefile = func4/img3_in.png
    '''
    ID = 3
    expected = 7293
    return do_test_func1(ID, expected)


def test_func1_4():
    '''
    imagefile = func4/img4_in.png
    '''
    ID = 4
    expected = 67857
    return do_test_func1(ID, expected)


# %% ----------------------------------- FUNC2 ------------------------- #

def do_test_func2(ID,val,expected):
    img_in = f'func2/img{ID}_in.png'
    img_out = f'func2/img{ID}_out.png'
    img_exp = f'func2/img{ID}_exp.png'
    # remove the previous image each time if it is there
    if os.path.exists(img_out):
        os.remove(img_out)
    # now run
    res = program.func2(img_in, img_out,val)
    if res == None:
        raise testlib.NotImplemented
    testlib.check_img_file(img_out, img_exp)
    testlib.check_val(res, expected)
    return 7/4


def test_func2_1():
    '''
    imagefile = func2/img1_in.png
    output_imagefile = func2/img1_out.png
    '''
    ID = 1
    return do_test_func2(ID,100,0)


def test_func2_2():
    '''
    imagefile = func2/img2_in.png
    output_imagefile = func2/img2_out.png
    '''
    ID = 2
    return do_test_func2(ID,100,256*256)


def test_func2_3():
    '''
    imagefile = func2/img3_in.png
    output_imagefile = func2/img3_out.png
    '''
    ID = 3
    return do_test_func2(ID,512,256*256)


def test_func2_4():
    '''
    imagefile = func2/img4_in.png
    output_imagefile = func2/img4_out.png
    '''
    ID = 4
    return do_test_func2(ID,315,262144)

# %% ----------------------------------- FUNC3 ------------------------- #


def do_test_func3(ID, expected):
    img_in  = f'func3/image0{ID}.png'

    res = program.func3(img_in)
    if res != expected:
        testlib.checkList(res, expected)
    return 10/4


def test_func3_1():    
    """
    imm_in = 'func3/image01.png'
    expected = [('H', 5, 9, 11), ('H', 1, 15, 17), ('H', 16, 10, 14), 
                ('V', 7, 10, 14), ('V', 17, 13, 19)]
    """
    ID = 1
    expected = [('H', 5, 9, 11), ('H', 1, 15, 17), ('H', 16, 10, 14), 
                ('V', 7, 10, 14), ('V', 17, 13, 19)]
    return do_test_func3(ID,expected)

def test_func3_2():    
    """
    imm_in = 'func3/image02.png'
    expected = [('H', 47, 23, 27), ('V', 37, 4, 8), ('V', 7, 43, 47), ('V', 2, 26, 31), 
                ('V', 38, 37, 43), ('H', 44, 12, 23), ('H', 21, 33, 47), ('H', 37, 18, 33), 
                ('H', 35, 5, 26), ('H', 23, 3, 32)]
    """
    ID = 2
    expected = [('H', 47, 23, 27), ('V', 37, 4, 8), ('V', 7, 43, 47), ('V', 2, 26, 31), 
                ('V', 38, 37, 43), ('H', 44, 12, 23), ('H', 21, 33, 47), ('H', 37, 18, 33), 
                ('H', 35, 5, 26), ('H', 23, 3, 32)]
    return do_test_func3(ID,expected)


def test_func3_3():    
    """
    imm_in = 'func3/image03.png'
    expected = [('H', 55, 46, 47), ('V', 7, 132, 133), ('H', 2, 46, 47), ('H', 102, 44, 47), 
                ('H', 131, 37, 41), ('V', 35, 132, 136), ('V', 29, 116, 120), ('H', 107, 32, 37), 
                ('H', 17, 38, 44), ('H', 5, 37, 46), ('H', 141, 34, 45), ('H', 85, 4, 17), 
                ('V', 32, 48, 62), ('V', 44, 77, 95), ('H', 6, 5, 26), ('V', 21, 83, 105), 
                ('V', 12, 104, 139), ('V', 27, 110, 146), ('V', 2, 41, 103), ('V', 26, 23, 104)]    
    """
    ID = 3
    expected = [('H', 55, 46, 47), ('V', 7, 132, 133), ('H', 2, 46, 47), ('H', 102, 44, 47), 
                ('H', 131, 37, 41), ('V', 35, 132, 136), ('V', 29, 116, 120), ('H', 107, 32, 37), 
                ('H', 17, 38, 44), ('H', 5, 37, 46), ('H', 141, 34, 45), ('H', 85, 4, 17), 
                ('V', 32, 48, 62), ('V', 44, 77, 95), ('H', 6, 5, 26), ('V', 21, 83, 105), 
                ('V', 12, 104, 139), ('V', 27, 110, 146), ('V', 2, 41, 103), ('V', 26, 23, 104)]    
    return do_test_func3(ID,expected)

def test_func3_4():    
    """
    imm_in = 'func3/image04.png'
    expected = [('V', 80, 181, 183), ('V', 64, 1, 3), ('V', 81, 191, 194), ('V', 21, 187, 190), 
                ('H', 33, 61, 66), ('V', 16, 77, 83), ('H', 2, 81, 87), ('V', 5, 92, 99), 
                ('H', 125, 65, 73), ('V', 12, 189, 197), ('V', 96, 188, 197), ('H', 167, 81, 91), 
                ('V', 80, 104, 116), ('H', 136, 3, 16), ('V', 95, 160, 174), ('H', 61, 34, 52), 
                ('H', 26, 15, 33), ('H', 54, 55, 82), ('H', 52, 69, 96), ('H', 101, 50, 78), 
                ('H', 113, 5, 35), ('V', 64, 64, 96), ('V', 87, 67, 102), ('V', 7, 58, 96), 
                ('H', 14, 54, 96), ('V', 91, 68, 111), ('H', 177, 5, 63), ('H', 16, 23, 84), 
                ('H', 37, 24, 86), ('H', 152, 8, 90)]    
    """
    ID = 4
    expected = [('V', 80, 181, 183), ('V', 64, 1, 3), ('V', 81, 191, 194), ('V', 21, 187, 190), 
                ('H', 33, 61, 66), ('V', 16, 77, 83), ('H', 2, 81, 87), ('V', 5, 92, 99), 
                ('H', 125, 65, 73), ('V', 12, 189, 197), ('V', 96, 188, 197), ('H', 167, 81, 91), 
                ('V', 80, 104, 116), ('H', 136, 3, 16), ('V', 95, 160, 174), ('H', 61, 34, 52), 
                ('H', 26, 15, 33), ('H', 54, 55, 82), ('H', 52, 69, 96), ('H', 101, 50, 78), 
                ('H', 113, 5, 35), ('V', 64, 64, 96), ('V', 87, 67, 102), ('V', 7, 58, 96), 
                ('H', 14, 54, 96), ('V', 91, 68, 111), ('H', 177, 5, 63), ('H', 16, 23, 84), 
                ('H', 37, 24, 86), ('H', 152, 8, 90)]    
    return do_test_func3(ID,expected)


# %% ----------------------------------- FUNC4 ------------------------- #

def do_test_func4(ID, expected):
    img_in = f'func4/img{ID}_in.png'
    img_out = f'func4/img{ID}_out.png'
    img_exp = f'func4/img{ID}_exp.png'
    # remove the previous image each time if it is there
    if os.path.exists(img_out):
        os.remove(img_out)
    # now run

    res = program.func4(img_in, img_out)
    if res == None:
        raise testlib.NotImplemented
    testlib.check_val(res, expected)
    testlib.check_img_file(img_out, img_exp)
    return 8/4


def test_func4_1():
    '''
    imagefile = func4/img1_in.png
    output_imagefile = func4/img1_out.png
    '''
    ID = 1
    expected = 10
    return do_test_func4(ID, expected)


def test_func4_2():
    '''
    imagefile = func4/img2_in.png
    output_imagefile = func4/img2_out.png
    '''
    ID = 2
    expected = 5
    return do_test_func4(ID, expected)


def test_func4_3():
    '''
    imagefile = func4/img3_in.png
    output_imagefile = func4/img3_out.png
    '''
    ID = 3
    expected = 0
    return do_test_func4(ID, expected)


def test_func4_4():
    '''
    imagefile = func4/img4_in.png
    output_imagefile = func4/img4_out.png
    '''
    ID = 4
    expected = 4056
    return do_test_func4(ID, expected)


# %% --------------------- TESTS ---------------------
tests = [
    # TO RUN ONLY SOME OF THE TESTS, comment any of the following entries
    # PER DISATTIVARE ALCUNI TEST, commentare gli elementi seguenti
    test_func1_1, test_func1_2, test_func1_3, test_func1_4,
    test_func2_1, test_func2_2, test_func2_3, test_func2_4,
    test_func3_1, test_func3_2, test_func3_3, test_func3_4,
    test_func4_1, test_func4_2, test_func4_3, test_func4_4,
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

