from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

API_KEY = 'abc123xyz'

def authenticate(request):
    if request.GET.get('key') == API_KEY:
        return HttpResponse('Access granted', status=200)
    else:
        return HttpResponse('Access denied', status=403)

def home(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
