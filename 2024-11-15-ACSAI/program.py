#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# type: ignore

"""
#####################    INSTRUCTIONS FOR THE SIMULATION.  ####################

FIRST OF ALL: Assign the following variables with your
    FIRST NAME, LAST NAME, REGISTRATION NUMBER

Add your implementations of the functions described below.
To get the score, execute the file grade.py contained in the folder.
To pass the simulation, it is sufficient to obtain a score greater than or equal to 18.
"""

name = "ronaldo"
surname = "demetrio"
student_id = "3525254"
PATH = "/Users/persicovincenzo/Downloads/Simulazioni/2024-11-15-ACSAI"


################################################################################
################################################################################
################################################################################

################################################################################
# %% ----------------------------------- FUNC.1 ------------------------------ #
################################################################################
'''func1: 6 marks

Define the function func1(file_in) that takes as input a string indicating
the path to a text file and returns a list of strings. The function opens the
text file and extracts all words, converting them all to lowercase. The
function returns a list of unique words found in the text file,
sorted in alphabetical order.
Words are sequences of characters (alphabetical and non-alphabetical)
separated by any number of spaces, tabs or newlines.

Example:
if file_in points to 'txt/in_01.txt', the function returns
expected = ['bat', 'car', 'cat', 'condor', 'rat']

'''


def func1(file_in):
    with open(file_in) as f:
        parole = [riga.split() for riga in f.read().splitlines()]
        parole = list(set([parola.lower() for riga in parole for parola in riga]))
        parole.sort()
    # your code goes here
    return parole


#print(func1('txt/in_01.txt'))
# print(func1('txt/in_02.txt'))
# print(func1('txt/in_03.txt'))
# print(func1('txt/in_04.txt'))


################################################################################
# %% -------------------------------- FUNC.2 --------------------------------- #
################################################################################
''' func2: 6 marks
Define the function func2(file_in_a)
that takes as input 1 string pointing to a text file.

The function opens the text files and looks for
sequences of any number of consecutive spaces.
Sequences of spaces cannot span multiple lines.
That is, a sequence of consecutive spaces will interrupt
when a newline character is reached.
The function returns the longest sequence of consecutive
spaces found in the file.

Example:
for input 'txt/in_01.txt' the function returns 
'''

#questo programma è rotto, la soluzione è corretta.
def func2(file_in_a):
    max_spazi = 0

    with open(file_in_a, encoding="utf-8") as f:
        for riga in f.read().splitlines():
            conta = 0
            for char in riga:
                if char == " ":
                    conta += 1
                    if conta > max_spazi:
                        max_spazi = conta
                else:
                    conta = 0

    return max_spazi


print(func2('txt/in_01.txt'))
print(func2('txt/in_02.txt'))
# print(func2('txt/in_03.txt'))
# print(func2('txt/in_04.txt'))

################################################################################
# %% -------------------------------- FUNC.3 --------------------------------- #
################################################################################
'''func3: 6 marks
Implement the func3(list_s, list_i, filepath): 
that takes as arguments: 
- a list of lists of strings, called list_s 
- a list of lists of integers, called list_i 
- a string filepath, indicating the path of a text file the function must write.
The inner lists of list_s and list_i have the same number of elements.
The function returns an integer.

For each list of words in list_s, the function writes a line in filepath.  
The writing order of the words on each line is specified 
by the corresponding list of integers in list_i, which should be 
considered as the positions of the words to read from the lists 
and write to the file.

The function returns the total number of words written to the out file.

Example if:
lists = [["monkey", "cat",], 
         ["panda", "alligator"], 
         ["zoo", 'zuu','zotero']] 
listi=  [[1, 0],	# first the word at position 1 then 0
         [0, 1],	# first the word at position 0 then 1
         [2, 1, 0]]	# first the word at position 2 then 1 then 0
the return value is 7 and the file out contains:

cat monkey
panda alligator
zotero zuu zoo
'''


def func3(list_s, list_i, filepath):
    conta = 0
    with open(filepath, "w") as f:
        for i in range(len(list_i)):
            for a in list_i[i]:
                f.write(str(list_s[i][a]))
                f.write(" ")
                conta += 1
            f.write("\n")
    # your code goes here
    return conta


# print(func3([["monkey", "cat"], ["panda", "alligator"], ["zoo", 'zuu', 'zotero']],
#     [[1, 0], [0, 1], [2, 1, 0]],
#     'txt/out_01.txt'))



################################################################################
# %% ----------------------------------- FUNC.4 ------------------------------ #
################################################################################
""" func4: 6 marks

    Write a function func4(list_A) that takes a list of tuples.
    In each tuple, the first item is a string, the second item is a list
    of integers.
    The function returns a dictionary, in which:
    - each key K is one of the strings in the tuples in list_A;
    - the corresponding value V is the list obtained by merging
    the lists in the tuples of list_A having K as first item, sorted
    in ascending order; V cannot contain duplicates.

    For example, if list_A = [("cat", [7, 3]), ("dog", [1, 4]), ("cat", [2, 7])]
    the function returns {"cat":[2, 3, 7], "dog": [1, 4]}
"""
#il codice è giusto è il grade.py rotto.

def func4(list_A):
    diz = {}
    for tupla in list_A:
        chiave, numeri = tupla
        if chiave not in diz:
            diz[chiave] = []
        for numero in numeri:
            if numero not in diz[chiave]:
                diz[chiave].append(numero)
    for key in diz:
        diz[key] = sorted(diz[key])
    return diz



# print(func4([("cat", [7, 3]), ("dog", [1, 4]), ("cat", [2, 7])]))
# print(func4([("cat", [1, 7, 3]), ("dog", [1, 4, 5, 7]), ("cat", [2, 7]), ("bat", [7, 6, 5, 4, 2])]))
# print(func4([("cat", [1, 7, 3]), ("dog", [1, 4, 5, 7]), ("cat", [2, 7]), ("bat", [7, 6, 5, 4, 2]),
#              ("dog", [1, 5, 4, 7]), ("velociraptor", [0])]))
# print(func4([("cat", [1]), ("dog", [1]), ("cat", [1]), ("bat", [1]),
#              ("dog", [1]), ("velociraptor", [0])]))

################################################################################
# %% -------------------------------- FUNC.5 --------------------------------- #
################################################################################

''' func5: 8 marks

Write a function func5(folderpath) that reads the content of a given folder,
including all files and subfolders within it, recursively.

The function should return a dictionary with the following keys and values:
- "file_paths": A list of file paths (as strings) for all files
  in the folder and its subfolders, sorted by the length of each path.
  If paths have the same length, they should be sorted alphabetically.
- "subfolder_paths": A list of paths (as strings) for all subfolders
  in the folder and its subfolders, sorted by the length of each path.
  If paths have the same length, they should be sorted alphabetically.

If the folder contains no files, "file_paths" should be an empty list.
If the folder contains no subfolders, "subfolder_paths" should be an empty list.

YOU CANNOT USE THE FUNCTION os.walk()

Hint:
- You can use the os.listdir() function to get a list of items in a folder.
- To create the full path for each item, join the folder path and item name with +'/'+.
- To check if an item is a file or a folder, use os.path.isfile() or os.path.isdir().

Example:

Suppose the folder contains the following structure:
- A file at "folder/b.txt"
- A file at "folder/subfolder/abc.txt"
- A file at "folder/a.txt"
- A subfolder at "folder/subfolder"
- A subfolder at "folder/subfolder/nested_folder"

The function will return:

{
  "file_paths": ["folder/a.txt", "folder/b.txt", "folder/subfolder/abc.txt"],
  "subfolder_paths": ["folder/subfolder", "folder/subfolder/nested_folder"]
}
'''
import os
from os import listdir
from os.path import isfile, isdir

def my_key(x):
    # your code goes here
    return(len(x),x)


def func5(folderpath):
    diz = {"file_paths":[], "subfolder_paths": []}
    for path in listdir(folderpath):
        fullpath = folderpath + "/" + path 
        if isdir(fullpath):
            diz["subfolder_paths"].append(fullpath)
            sub_diz = func5(fullpath)
            diz["file_paths"].extend(sub_diz["file_paths"])
            diz["subfolder_paths"].extend(sub_diz["subfolder_paths"])
        if isfile(fullpath):
            diz["file_paths"].append(fullpath)
    diz["file_paths"].sort(key=my_key)
    diz["subfolder_paths"].sort(key=my_key)
    return diz 


print(func5("func5/A"))
# print(func5("func5/B"))
# print(func5("func5/C"))
# print(func5("func5"))

###################################################################################
if __name__ == '__main__':
    # your tests go here
    print('*'*50)
    print('You have to run grade.py if you want to debug with the automatic grader.')
    print('Otherwise you can insert here you code to test the functions but you have to write your own tests')
    print('*'*50)
