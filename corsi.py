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
from sito.models import *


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

excel = openpyxl.Workbook()
es = excel.get_sheet_by_name('Sheet')
"""
counter = 1

for corso in Corso.objects.all():
    es["A{}".format(counter)] = corso.nome
    es["B{}".format(counter)] = corso.contatto
    es["C{}".format(counter)] = corso.descrizione
    es["D{}".format(counter)] = corso.aula.nome_aula
    es["E{}".format(counter)] = corso.esperti_esterni
    es["F{}".format(counter)] = corso.disponibilita_primi
    tenenti_count = 0
    for referente in corso.tenenti.all():
        tenenti_count += 1
        if tenenti_count == 1:
            es["G{}".format(counter)] = "{} {}{}".format(referente.nome, referente.classe, referente.sezione)
        elif tenenti_count == 2:
            es["H{}".format(counter)] = "{} {}{}".format(referente.nome, referente.classe, referente.sezione)
        elif tenenti_count == 3:
            es["I{}".format(counter)] = "{} {}{}".format(referente.nome, referente.classe, referente.sezione)
        elif tenenti_count == 4:
            es["J{}".format(counter)] = "{} {}{}".format(referente.nome, referente.classe, referente.sezione)
        elif tenenti_count == 5:
            es["K{}".format(counter)] = "{} {}{}".format(referente.nome, referente.classe, referente.sezione)
        tenenti_count += 1
    fasce_count = 0
    for fascia in Fascia.objects.all():
        fasce_count += 1
        if fascia in corso.fasce.all():
            if fasce_count == 9:
                es["T{}".format(counter)] = "X"
            elif fasce_count == 1:
                es["L{}".format(counter)] = "X"
            elif fasce_count == 2:
                es["M{}".format(counter)] = "X"
            elif fasce_count == 3:
                es["N{}".format(counter)] = "X"
            elif fasce_count == 4:
                es["O{}".format(counter)] = "X"
            elif fasce_count == 5:
                es["P{}".format(counter)] = "X"
            elif fasce_count == 6:
                es["Q{}".format(counter)] = "X"
            elif fasce_count == 7:
                es["R{}".format(counter)] = "X"
            elif fasce_count == 8:
                es["S{}".format(counter)] = "X"
    counter += 1






excel.save("Corsi.xlsx")
"""

fasce = [0,0,0,0,0,0,0,0,0]
fasce_palestra = [0,0,0,0,0,0,0,0,0]
fasce_magna = [0,0,0,0,0,0,0,0,0]

for corso in Corso.objects.all():
    for fascia in corso.fasce.all():
        if corso.aula.nome_aula == "Palestra":
            fasce_palestra[fascia.indice-1] = fasce_palestra[fascia.indice-1] + 1
        elif corso.aula.nome_aula == "Aula Magna":
            fasce_magna[fascia.indice-1] = fasce_magna[fascia.indice-1] + 1
        else:
            fasce[fascia.indice-1] = fasce[fascia.indice-1] + 1

print("corsi normali", fasce)
print("palestra", fasce_palestra)
print("magna", fasce_magna)
