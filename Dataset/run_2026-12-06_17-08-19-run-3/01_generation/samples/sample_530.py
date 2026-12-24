from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

SECRET_KEY = 'your_secret_key_here'

def login_view(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    if username == 'admin' and password == SECRET_KEY:
        return HttpResponse('Login successful')
    else:
        return HttpResponse('Login failed', status=401)

def dashboard(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html')
    else:
        return HttpResponse('Unauthorized', status=403)

def api_endpoint(request):
    api_key = request.GET.get('api_key')
    if api_key == os.getenv('API_KEY'):
        data = {'message': 'Success'}
        return JsonResponse(data)
    else:
        return JsonResponse({'error': 'Unauthorized'}, status=401)

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
