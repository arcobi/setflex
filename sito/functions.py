from .models import *

#manda approvazioni
#manda notifica quando tutti hanno approvato il corso (via mail)
#sistema il progressivo


def student_check(username):
    if Studente.objects.filter(utente__username=username).count() == 0:
        return False
    else:
        return True

def crea_corso(request, form):
    form_data = form.cleaned_data
    fasce_corso = []
    print(form.cleaned_data)
    for f in form_data['fasce']:
        fasce_corso.append(f)
    print(fasce_corso)
    tenenti = []
    for i in range(2,6):
        username = form_data["tenente_{}".format(i)].replace(" ", "")
        if username != "":
            if student_check(username) == False:
                return {"error": "True", "error_message": "username dello studente {} non corretto".format(i), "field": "tenente_{}".format(i)}
            studente = Studente.objects.get(utente__username=username)
            if studente.puo_iscriversi(fasce_corso) == False:
                return {"error": "True", "error_message": "Lo studente {} è gia iscritto ad altri corsi durante una o più delle fasce proposte".format(i), "field": "tenente_{}".format(i)}
            else:
                tenenti.append(studente)
    if Studente.objects.get(utente=request.user).puo_iscriversi(fasce_corso) == False:
        return {"error": "True", "error_message": "Sei già iscritto ad altri corsi in alcune fasce", "field": "fasce"}
    if form_data['progressivo'] == True: #needs testing
        crea_corso_multifascia(request, form, fasce_corso, tenenti)
    else:
        for f in fasce_corso:
            crea_corso_singolo(request, form, f, tenenti)
    return {'error': "False"}


def crea_corso_multifascia(request, form, fasce, tenenti):
    form_data = form.cleaned_data
    corso = Corso.objects.create(
        nome=form_data["nome"],
        descrizione=form_data["descrizione"],
        contatto=form_data["contatto"],
        aula=Aula.objects.get(id=1),
        esperti_esterni=form_data["esperti_esterni"],
        disponibilita_primi=form_data["disponibilita_primi"],
    )
    for fascia in fasce:
        corso.fasce.add(fascia)
        Statistiche.objects.get(fascia=fascia).corsi += 1
    corso.tenenti.add(Studente.objects.get(utente=request.user))
    corso.save()
    for st in tenenti:
        corso.tenenti.add(st)
        approvazione = Approvazione.objects.create(corso=corso, studente=st)
    corso.save()
    if corso.tenenti.all().count() == 1:
        corso.creato=True
    corso.save()
    Studente.objects.get(utente=request.user).iscrivi(corso)


def crea_corso_singolo(request, form, fascia, tenenti):
    form_data = form.cleaned_data
    corso = Corso.objects.create(
        nome=form_data["nome"],
        descrizione=form_data["descrizione"],
        contatto=form_data["contatto"],
        aula=Aula.objects.get(id=1),
        esperti_esterni=form_data["esperti_esterni"],
        disponibilita_primi=form_data["disponibilita_primi"],
    )
    corso.fasce.add(fascia)
    Statistiche.objects.get(fascia=fascia).corsi += 1
    corso.tenenti.add(Studente.objects.get(utente=request.user))
    corso.save()
    for st in tenenti:
        corso.tenenti.add(st)
        approvazione = Approvazione.objects.create(corso=corso, studente=st)
    corso.save()
    if corso.tenenti.all().count() == 1:
        corso.creato=True
    corso.save()
    Studente.objects.get(utente=request.user).iscrivi(corso)
