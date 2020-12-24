import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SetFlex.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)



if __name__ == '__main__':
    main()


import math
import string
from django.contrib.auth.models import User
from sito.models import Studente


from random import *
import openpyxl

def printProgressBar (iteration, total, prefix = '', suffix = '', decimals = 1, length = 100, fill = '█', printEnd = "\r"):
    """
    Call in a loop to create terminal progress bar
    @params:
        iteration   - Required  : current iteration (Int)
        total       - Required  : total iterations (Int)
        prefix      - Optional  : prefix string (Str)
        suffix      - Optional  : suffix string (Str)
        decimals    - Optional  : positive number of decimals in percent complete (Int)
        length      - Optional  : character length of bar (Int)
        fill        - Optional  : bar fill character (Str)
        printEnd    - Optional  : end character (e.g. "\r", "\r\n") (Str)
    """
    percent = ("{0:." + str(decimals) + "f}").format(100 * (iteration / float(total)))
    filledLength = int(length * iteration // total)
    bar = fill * filledLength + '-' * (length - filledLength)
    print('\r%s |%s| %s%% %s' % (prefix, bar, percent, suffix), end = printEnd)
    # Print New Line on Complete
    if iteration == total:
        print()

riga = 2

characters =  string.digits

excel_document = openpyxl.load_workbook("alunni2021.xlsx")
sheet = excel_document.get_sheet_by_name("Foglio 1")
pw = openpyxl.Workbook()
password_sheet = pw.get_sheet_by_name('Sheet')

while riga <= 1416:

    printProgressBar(riga, 1416)

    classe = int(sheet.cell(row=riga, column=3).value)
    sezione = str(sheet.cell(row=riga, column=4).value)
    cognome = str(sheet.cell(row=riga, column=1).value)
    nome = str(sheet.cell(row=riga, column=2).value)

    password =  "".join(choice(characters) for x in range(randint(8, 8)))
    nome_utente = cognome.split()[-1] + nome.split()[0] + str(classe) + sezione

    utente = User.objects.create_user(nome_utente, password=password)
    utente.is_staff = False
    utente.is_superuser = False
    utente.save()

    password_sheet["A{}".format(riga-1)] = nome_utente
    password_sheet["B{}".format(riga-1)] = password

    studente = Studente.objects.create(nome = cognome + " " + nome,
                                       utente = utente,
                                       classe = classe,
                                       sezione = sezione)
    studente.save()
    
    riga += 1

Studente.objects.create(nome="Vincent Bossaerts", utente=User.objects.get(username="vivi"), classe=4, sezione="B")
pw.save("Pw.xlsx")
