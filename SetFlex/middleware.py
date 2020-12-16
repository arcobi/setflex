from django.conf import settings
from django.shortcuts import redirect

from datetime import datetime

EXEMPTS_URLS = [settings.LOGIN_URL]
if hasattr(settings, 'LOGIN_EXEMPT_URLS'):
    EXEMPTS_URLS += settings.LOGIN_EXEMPT_URLS

class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        assert hasattr(request, 'user')
        if not request.user.is_authenticated:
            path = request.path_info
            if path not in EXEMPTS_URLS:
                return redirect(settings.LOGIN_URL)
        return None

class CountDownMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        today = datetime.today()
        scadenza = datetime(2021, 1, 20, 12, 0, 0, 0)
        delta_time = scadenza - today
        path = request.path_info
        if delta_time.seconds > 0:
            if not path in ['/crea', '/approva', '/accounts/login', '/accounts/logout', '/accounts/login/', '/countdown', '/', '/info']:
                if path[1:6] != "admin" and path[1:15] != "username_check":
                    if request.user.is_staff == False:
                        return redirect('/countdown')
        return None
