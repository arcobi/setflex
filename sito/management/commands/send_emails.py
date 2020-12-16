from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = "resets corsi and iscrizioni"

    def handle(self, *args, **kwargs):
        print()
