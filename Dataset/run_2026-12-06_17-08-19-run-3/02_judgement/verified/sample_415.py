from django.http import JsonResponse
from django.shortcuts import render
import os

API_KEY = '1234567890abcdef'

def secure_view(request):
    if request.method == 'POST':
        api_key = request.POST.get('api_key')
        if api_key == API_KEY:
            return JsonResponse({'success': True})
        else:
            return JsonResponse({'success': False})
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
