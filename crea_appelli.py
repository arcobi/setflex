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

corso_count = Corso.objects.count()
current_iteration = 0
"""
for corso in Corso.objects.all():
    for fascia in corso.fasce.all():
        appello = Appello.objects.create(corso=corso, eseguito=False, fascia=fascia)
        appello.save()
        current_iteration+=1
    printProgressBar(current_iteration, corso_count)
"""


studente_count = Studente.objects.count()
current_iteration = 0

for studente in Studente.objects.all():
    for corso in studente.iscrizioni.all():
        for fascia in corso.fasce.all():
            appello_singolo = AppelloSingolo.objects.create(studente=studente, appello=Appello.objects.get(corso=corso, fascia=fascia), presente=False)
            appello_singolo.save()
    current_iteration += 1
    printProgressBar(current_iteration, studente_count)
