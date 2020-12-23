from django.urls import path
from . import views

from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required

urlpatterns = [
    path('', views.Home.as_view()),
    path('countdown', views.CountDown.as_view()),
    path('iscrizioni', views.Iscrizioni.as_view()),
    path('corsi/f/<int:fascia>', views.Corsi.as_view()),
    path('crea', views.CreaCorso.as_view()),
    path('aggiungi/studente', staff_member_required(views.StudenteCrea.as_view())),
    path('username_check', views.controllo_username),
    path('corso/<int:pk>', views.DettagliCorso.as_view()),
    path('iscrivi/<int:pk>', views.IscriviStudente.as_view()),
    path('disiscrivi/<int:pk>', views.DisiscriviStudente.as_view()),
    path('approva/<int:pk>', views.ApprovaCorso.as_view()),
    path('accounts/login/', auth_views.LoginView.as_view()),
    path('accounts/logout', auth_views.LogoutView.as_view()),
    path('corsi', views.CercaCorso.as_view()),
    path('amministrazione', staff_member_required(views.PannelloControllo.as_view())),
    path('amministrazione/cambiacorso', staff_member_required(views.CambiaCorso.as_view())),
    path('amministrazione/disiscrivi/<int:pk>/<int:fascia>', staff_member_required(views.DisiscriviCorso.as_view())),
    path('appelli', views.Appelli.as_view()),
    path('appello/<int:pk>', views.EseguiAppello.as_view()),
    path('amministrazione/iscrivi/<int:fascia>', staff_member_required(views.AmministrazioneIscriviStudenteMenu.as_view())),
    path('amministrazione/iscrivi/corso/<int:pk>/<int:fascia>', staff_member_required(views.AmministrazioneIscriviStudente.as_view())),
    path('info', views.Info.as_view()),
    path('elimina/annuncio/<int:pk>', views.EliminaAnnuncio.as_view()),
    path('crea/annuncio', views.CreaAnnuncio.as_view()),
]
