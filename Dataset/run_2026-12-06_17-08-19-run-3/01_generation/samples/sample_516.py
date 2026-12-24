import html

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def vulnerable_view(request):
    user_input = request.GET.get('input', '')
    return HttpResponse(f'<p>{user_input}</p>')

def secure_view(request):
    user_input = request.GET.get('input', '')
    safe_input = html.escape(user_input)
    return HttpResponse(f'<p>{safe_input}</p>')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    from django.test import Client
    client = Client()
    response = client.get('/vulnerable/', {'input': '<script>alert(1)</script>'})
    print(response.content)
    response = client.get('/secure/', {'input': '<script>alert(1)</script>'})
    print(response.content)
