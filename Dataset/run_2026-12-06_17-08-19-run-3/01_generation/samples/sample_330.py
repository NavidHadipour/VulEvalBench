from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    password = request.GET.get('password', '')
    md5_hash = hashlib.md5(password.encode()).hexdigest()
    return JsonResponse({'hash': md5_hash})

def home(request):
    return render(request, 'home.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
