from django import template

register = template.Library()

def reminder(value, arg):
    return value % arg

register.filter('reminder', reminder)



def corso_fascia(value, arg):
    for corso in value:
        if arg in corso.fasce.all():
            return corso
    else:
        return "False"

register.filter('corso_fascia', corso_fascia)

def appelli_fascia(value, arg):
    for appello in value:
        if arg == appello.appello.fascia:
            return appello
    else:
        return "False"

register.filter('appelli_fascia', appelli_fascia)
