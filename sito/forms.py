from django import forms
from .models import *

class CreaCorsoForm(forms.ModelForm):
    progressivo = forms.BooleanField(required=False)
    tenente_2 = forms.CharField(max_length=152, label='Tenente 2', required=False, widget=forms.TextInput(attrs={'class': 'uk-input', 'placeholder': 'inserisci l\'username dello studente'}))
    tenente_3 = forms.CharField(max_length=152, label='Tenente 3', required=False, widget=forms.TextInput(attrs={'class': 'uk-input', 'placeholder': 'inserisci l\'username dello studente'}))
    tenente_4 = forms.CharField(max_length=152, label='Tenente 4', required=False, widget=forms.TextInput(attrs={'class': 'uk-input', 'placeholder': 'inserisci l\'username dello studente'}))
    tenente_5 = forms.CharField(max_length=152, label='Tenente 5', required=False, widget=forms.TextInput(attrs={'class': 'uk-input', 'placeholder': 'inserisci l\'username dello studente'}))
    class Meta:
        model = Corso
        fields = (
            'nome',
            'descrizione',
            'contatto',
            'fasce',
            #'aula',
            'esperti_esterni',
            'disponibilita_primi'
        )
        widgets = {
            'nome': forms.TextInput(attrs={'placeholder': 'nome del corso', 'class': 'uk-input'}),
            'descrizione': forms.TextInput(attrs={'rows': '5', 'placeholder': 'descrizione del corso', 'class': 'uk-textarea'}),
            'contatto': forms.TextInput(attrs={'class': 'uk-input', 'placeholder': 'inserisci la tua email (facoltativo)'}),
            'fasce': forms.CheckboxSelectMultiple(),
            #'aula': forms.Select(choices=Aula.objects.all(), attrs={'class': 'uk-select'}),
            'esperti_esterni': forms.TextInput(attrs={'placeholder': 'inserisci qui eventuali esperti esterni', 'class': 'uk-input', 'size': '20'})
            }
        labels = {
            "disponibilita_primi": "disponibilità primi"
        }

class CreaAnnuncioForm(forms.ModelForm):

    class Meta:
        model = Annuncio
        fields = (
            'titolo',
            'descrizione',
            'link',
            'corso',
        )
        widgets = {
            'titolo': forms.TextInput(attrs={'placeholder': 'titolo dell\'annuncio', 'class': 'uk-input'}),
            'descrizione': forms.TextInput(attrs={'rows': '5', 'placeholder': 'contenuto (facoltativo)', 'class': 'uk-textarea'}),
            'link': forms.TextInput(attrs={'placeholder': 'eventuale url (facoltativo)', 'class': 'uk-input'}),
            'corso': forms.Select(attrs={'class': 'uk-select'}),
        }