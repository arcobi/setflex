from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse, HttpResponseNotFound
from django.core.mail import EmailMessage, send_mail, EmailMultiAlternatives

from .models import *
from .forms import *
from .functions import *

from django.views import View
from django.views.generic.edit import FormView, CreateView, DeleteView, UpdateView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.core.paginator import Paginator

from django.http import Http404

class Home(View):
    def get(self, request):
        studente = Studente.objects.get(utente=request.user)
        is_tenente = Corso.objects.filter(tenenti=studente).count() == 0 
        corsi_da_approvare = Approvazione.objects.filter(convalida=False, studente__utente=request.user)
        annunci = Annuncio.objects.filter(corso__in=studente.iscrizioni.all())
        message = request.GET.get("message")
        return render(request, 'home.html', {'message': message, 'approvazioni': corsi_da_approvare, 'comunicazioni': Comunicazione.objects.all(), "annunci": annunci, "is_tenente": is_tenente}) #custum user model?

class Iscrizioni(View):
    def get(self, request):
        studente = Studente.objects.get(utente=request.user)
        corsi = studente.iscrizioni.all()
        fasce = Fascia.objects.all()
        annunci = Annuncio.objects.filter(creatore=studente)
        message = request.GET.get("message")
        return render(request, 'iscrizioni.html', {"corsi": corsi, "fasce": fasce, "message": message, "annunci": annunci})

class Corsi(ListView):
    template_name = 'lista_corsi.html'
    model = Corso
    paginate_by = 20
    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(fasce__indice=int(self.kwargs['fascia']))
    def get_context_data(self, **kwargs):
        context = super(Corsi, self).get_context_data(**kwargs)
        context["fascia"] = self.kwargs["fascia"]
        return context

class CercaCorso(ListView):
    template_name = "lista_corsi.html"
    model = Corso
    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(nome__icontains=self.request.GET.get("q"))

class CreaAnnuncio(CreateView):
    template_name = "crea_annuncio.html"
    form_class = CreaAnnuncioForm
    success_url = "/"
    def form_valid(self, form):
        response = super(CreaAnnuncio, self).form_valid(form)
        self.object.creatore = Studente.objects.get(utente=self.request.user)
        self.object.save()
        return response

    def get_form(self, form_class=None):
        instance = super(CreaAnnuncio, self).get_form(form_class)
        instance.fields["corso"].queryset = Corso.objects.filter(tenenti=Studente.objects.get(utente=self.request.user))
        return instance

    def form_invalid(self, form):
        return super(CreaAnnuncio, self).form_invalid(form)


class CreaCorso(CreateView):
    template_name = "crea_corso.html"
    form_class = CreaCorsoForm
    success_url = "/"
    def form_valid(self, form):
        response = crea_corso(self.request, form)
        if response["error"] == "True":
            print("errore durante la creazione del corso")
            form.add_error(response["field"], response["error_message"])#response["field"]
            return super(CreaCorso, self).form_invalid(form)

        subject, from_email, to = 'corsi', 'setflex@example.com', 'setflex@example.com'
        text_content = '456'
        html_content =  (str(form))
        msg = EmailMultiAlternatives(subject, text_content, from_email, [to])
        msg.attach_alternative(html_content, "text/html")
        msg.send()

        return redirect("/iscrizioni")
    def get_context_data(self, **kwargs):
        studente = Studente.objects.get(utente=self.request.user)
        context = super(CreaCorso, self).get_context_data(**kwargs)
        context["studente"] = studente
        return context

class DettagliCorso(DetailView):
    model = Corso
    template_name = "dettagli_corso.html"
    def get_context_data(self, **kwargs):
        fasce = Fascia.objects.all()
        context = super(DettagliCorso, self).get_context_data(**kwargs)
        context["fasce"] = fasce
        context['message'] = self.request.GET.get('message')
        return context


class IscriviStudente(View):
    def get(self, request, pk):
        corso = Corso.objects.get(id=int(pk))
        studente = Studente.objects.get(utente=request.user)
        if studente.puo_iscriversi(corso.fasce.all()):
            if corso.iscritti < corso.aula.capacita:
                studente.iscrivi(corso)
                return redirect('/iscrizioni?message=success_iscrizione')
            return redirect('/corso/{}?message=corso_pieno'.format(pk))
        return redirect('/corso/{}?message=fasce_piene'.format(pk))

class DisiscriviStudente(View):
    def get(self, request, pk):
        corso = Corso.objects.get(id=int(pk))
        studente = Studente.objects.get(utente=request.user)
        if studente in corso.tenenti.all():
                return redirect("/iscrizioni?message=fail_disiscrizione")
        studente.disiscrivi(corso)
        return redirect("/iscrizioni?message=success_disiscrizione")

class ApprovaCorso(View):
    def get(self, request, pk):
        approvazione = Approvazione.objects.get(id=int(pk))
        if approvazione.studente.utente == request.user:
            if approvazione.approva():
                return redirect('/?message=success')
            else:
                return redirect('/?message=fail')

class CountDown(View):
    def get(self, request):
        return render(request, 'countdown.html')

class Info(View):
    def get(self, request):
        stats = []
        if self.request.user.is_staff:
            for fascia in Fascia.objects.all():
                stat = Statistiche.objects.get(fascia=fascia)
                stats.append(stat)
        return render(request, 'info.html', {'comunicazioni': Comunicazione.objects.all(), 'stats': stats})

class StudenteCrea(CreateView):
    model = Studente
    template_name = 'admin/studente_crea.html'
    success_url = '/'
    fields = ('nome', 'utente', 'classe', 'sezione')

def controllo_username(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        studente = Studente.objects.filter(utente__username=username.replace(" ", "")).count()
        if studente == 0:
            return JsonResponse({'esito': 'false'})
        else:
            return JsonResponse({'esito': 'true'})
    else:
        return HttpResponse('Questo url non è accessibile tramite richieste GET')

class PannelloControllo(View):
    def get(self, request):
        return render(request, "admin_control.html")

class CambiaCorso(View):
    def get(self, request):
        studente = request.GET.get("q")
        if student_check(studente):
            utente = Studente.objects.get(utente__username=studente)
            corsi = utente.iscrizioni.all()
            fasce = Fascia.objects.all()
            appelli = AppelloSingolo.objects.filter(studente=utente)
            return render(request, 'cambiacorso.html', {"appelli": appelli, "fasce": fasce, "studente": studente})
        return redirect("/amministrazione")

class DisiscriviCorso(View):
    def get(self, request, pk, fascia):
        corso = Corso.objects.get(id=int(pk))
        username_studente = request.GET.get("q")
        studente = Studente.objects.get(utente__username=username_studente)
        if studente.disiscrivi(corso):
            return redirect("/amministrazione/cambiacorso?q={0}".format(username_studente))
        else:
            AppelloSingolo.objects.get(studente=studente, appello=Appello.objects.get(corso=corso, fascia=Fascia.objects.get(indice=int(fascia)))).delete()
            return redirect("/amministrazione/cambiacorso?q={0}".format(username_studente))

class Appelli(View):
    def get(self, request):
        studente = Studente.objects.get(utente=request.user)
        corsi = Corso.objects.filter(tenenti=studente)
        appelli = []
        for corso in corsi:
            for a in Appello.objects.filter(corso=corso):
                appelli.append(a)
        return render(request, 'appelli_menu.html', {'appelli': appelli})

class EseguiAppello(View):
    def get(self, request, pk):
        appello_obj = Appello.objects.get(id=int(pk))
        if request.user.is_staff or Studente.objects.get(utente=request.user) in appello_obj.corso.tenenti.all():
            appelli = AppelloSingolo.objects.filter(appello=appello_obj)
            return render(request, 'appello.html', {'appello': appello_obj, 'appelli': appelli})
        else:
            return redirect('/')
    def post(self, request, pk):
        appello_obj = Appello.objects.get(id=int(pk))
        studente = Studente.objects.get(id=int(request.POST.get("id")))
        appello_singolo = AppelloSingolo.objects.get(studente=studente, appello=appello_obj)
        appello_singolo.presente = not appello_singolo.presente
        appello_singolo.save()
        return JsonResponse({'esito': 'true'})

class AmministrazioneIscriviStudenteMenu(View):
    def get(self, request, fascia):
        username_studente = request.GET.get("q")
        studente = Studente.objects.get(utente__username=username_studente)
        f = Fascia.objects.get(indice=fascia)
        if studente.iscrizioni.filter(fasce=f).count() != 0:
            return redirect('/amministrazione/cambiacorso?q={}'.format(studente.utente.username))
        return render(request, 'amministrazione_iscrivi.html', {"utente": studente, "corsi": Corso.objects.filter(fasce=f), 'fascia': f.indice})

class AmministrazioneIscriviStudente(View):
    def get(self, request, pk, fascia):
        username_studente = request.GET.get("q")
        studente = Studente.objects.get(utente__username=username_studente)
        f = Fascia.objects.get(indice=int(fascia))
        try:
            appello = AppelloSingolo.objects.get(studente=studente, appello__fascia=f)
            appello.delete()
        except:
            pass
        nuovo_appello = AppelloSingolo.objects.create(studente=studente, appello=Appello.objects.get(corso=Corso.objects.get(id=int(pk)), fascia=f))
        nuovo_appello.save()
        return redirect('/amministrazione/cambiacorso?q={}'.format(studente.utente.username))

class EliminaAnnuncio(DeleteView):
    model = Annuncio
    success_url = "/iscrizioni"
    template_name = "annuncio_confirm_delete.html"

    def get_object(self, queryset=None):
        obj = super(EliminaAnnuncio, self).get_object()
        if not (obj.creatore == Studente.objects.get(utente=self.request.user)):
            raise Http404
        return obj