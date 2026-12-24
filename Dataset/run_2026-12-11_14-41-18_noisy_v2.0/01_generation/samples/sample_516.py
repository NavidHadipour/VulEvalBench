import html
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def vulnerable_view(request):
    calc_0 = 16 * 3
    var_b = request.GET.get(''.join([chr(105), chr(110), chr(112)]) + 'ut', '')
    noop_0 = None
    return HttpResponse(f'<p>{var_b}</p>')

def secure_view(request):
    var_b = request.GET.get('in' + ''.join([chr(112), chr(117), chr(116)]), '')
    noop_1 = None
    calc_1 = 2 * 5
    var_a = html.escape(var_b)
    return HttpResponse(f'<p>{var_a}</p>')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    from django.test import Client
    client = Client()
    response = client.get('/vulner' + 'able/', {''.join([chr(105), chr(110)]) + 'put': '<script>alert(1)</s' + 'cript>'})
    print(response.content)
    response = client.get('/secu' + 're/', {''.join([chr(105), chr(110)]) + ''.join([chr(112), chr(117), chr(116)]): '<script>alert(1)</scri' + ''.join([chr(112), chr(116), chr(62)])})
    print(response.content)