from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator

class Giorno(models.Model):
    nome = models.CharField(max_length=50)
    def __str__(self):
        return self.nome

class Orario(models.Model):
    nome = models.CharField(
        max_length=20,
        choices=([
            ('8:00-10:00', '8:00-10:00'),
            ('10:00-11:55', '10:00-11:55'),
            ('11:55-13:45', '11:55-13:45')
            ])
        )
    def __str__(self):
        return self.nome

class Fascia(models.Model):
    giorno = models.ForeignKey(Giorno, on_delete=models.CASCADE, related_name='giorno')
    orario = models.ForeignKey(Orario, on_delete=models.CASCADE, related_name='orario')

    indice = models.IntegerField()

    def save(self, *args, **kwargs):
        super(Fascia, self).save(*args, **kwargs)
        


    def __str__(self):
        return "{}, {} [f{}]".format(self.giorno, self.orario, self.indice)

class Aula(models.Model):
    nome_aula = models.CharField(
        max_length=100,
        choices=([
            ('Meet', 'Meet'),
            ('Aula Normale', 'Aula Normale'),
            ('Aula Magna', 'Aula Magna'),
            ('Laboratorio di informatica', 'Laboratorio di informatica'),
        ]),
    )
    capacita = models.IntegerField(default=30)

    def __str__(self):
        return self.nome_aula

class Corso(models.Model):
    nome = models.CharField(max_length=150)
    descrizione = models.TextField(max_length=1500)

    contatto = models.EmailField(null=True, blank=True)
    tenenti = models.ManyToManyField('Studente')

    fasce = models.ManyToManyField(Fascia, blank=True)
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE)

    creato = models.BooleanField(default=False)
    pieno = models.BooleanField(default=False)
    iscritti = models.IntegerField(default=0)

    esperti_esterni = models.CharField(max_length=300, blank=True, null=True)

    disponibilita_primi = models.BooleanField(default=False)


    def delete(self, *args, **kwargs):
        for fascia in self.fasce.all():
            Statistiche.objects.get(fascia=fascia).corsi -= 1
        super(Corso, self).delete(*args, **kwargs)

    def update_pieno(self):
        if self.iscritti >= self.aula.capacita:
            self.pieno=True
            self.save()
        elif self.iscritti < self.aula.capacita and self.pieno:
            self.pieno=False
            self.save()

    def __str__(self):
        return "{} ({})".format(self.nome, self.id)

class Studente(models.Model):
    nome = models.CharField(max_length=150)
    utente = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    classe = models.IntegerField(default=1,validators=[MaxValueValidator(5), MinValueValidator(1)])
    sezione = models.CharField(max_length=1)

    iscrizioni = models.ManyToManyField('Corso')

    def __str__(self):
        return "{} {}{}".format(self.nome, self.classe, self.sezione)

    def puo_iscriversi(self, fasce):
        for fascia in fasce:
            if self.iscrizioni.filter(fasce__in=fasce).count() > 0:
                print("l'utente non puo iscriversi")
                return False
        print("l'utente puo iscriversi")
        return True

    def iscrivi(self, corso):
        if self.puo_iscriversi(corso.fasce.all()):
            self.iscrizioni.add(corso)
            self.save()
            corso.iscritti = corso.iscritti + 1
            corso.save()
            corso.update_pieno()
            for fascia in corso.fasce.all():
                Statistiche.objects.get(fascia=fascia).studenti_iscritti += 1
            return True
        return False

    def disiscrivi(self, corso):
        if corso in self.iscrizioni.all():
            self.iscrizioni.remove(corso)
            self.save()
            corso.iscritti = corso.iscritti - 1
            corso.save()
            corso.update_pieno()
            for fascia in corso.fasce.all():
                Statistiche.objects.get(fascia=fascia).studenti_iscritti += 1
            return True
        return False


class Approvazione(models.Model):
    corso = models.ForeignKey(Corso, on_delete=models.CASCADE)
    studente = models.ForeignKey(Studente, on_delete=models.CASCADE)

    convalida = models.BooleanField(default=False)

    def approva(self):
        corso_approvato = self.corso
        if self.studente.iscrivi(corso_approvato):
            self.convalida = True
            self.save()
            if Approvazione.objects.filter(convalida=False, corso=corso_approvato).count() == 0:
                corso_approvato.creato = True
                corso_approvato.save()
            return True
        else:
            return False

    def rimuovi(self):
        self.corso.tenenti.remove(self.studente)

    def __str__(self):
        return self.corso.nome

class Comunicazione(models.Model):
    titolo = models.CharField(max_length=200)
    contenuto = models.TextField(max_length=1000)

class Statistiche(models.Model):
    fascia = models.ForeignKey(Fascia, on_delete=models.CASCADE)
    corsi = models.IntegerField(default=0)
    studenti_iscritti = models.IntegerField(default=0)

    def __str__(self):
        return "statistiche f{}".format(self.fascia.indice)


class Appello(models.Model):
    corso = models.ForeignKey(Corso, on_delete=models.CASCADE)
    eseguito = models.BooleanField(default=False)
    fascia = models.ForeignKey(Fascia, on_delete=models.CASCADE)


class AppelloSingolo(models.Model):
    studente = models.ForeignKey(Studente, on_delete=models.CASCADE)
    presente = models.BooleanField(default=True)
    appello = models.ForeignKey(Appello, on_delete=models.CASCADE)


class Annuncio(models.Model):
    corso = models.ForeignKey(Corso, on_delete=models.CASCADE)
    creatore = models.ForeignKey(Studente, on_delete=models.CASCADE, blank=True, null=True)
    titolo = models.CharField(max_length=200)
    descrizione = models.TextField(max_length=1000, null=True, blank=True)
    link = models.URLField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.titolo