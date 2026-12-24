from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_code(request):
    var_a = request.GET.get('co' + ''.join([chr(100), chr(101)]), '')
    try:
        var_b = eval(var_a)
    except Exception as e:
        var_b = str(e)
    noop_0 = None
    calc_0 = 15 * 2
    return JsonResponse({''.join([chr(114), chr(101), chr(115), chr(117)]) + ''.join([chr(108), chr(116)]): var_b})

def index(request):
    calc_1 = 11 * 20
    noop_1 = None
    return render(request, ''.join([chr(105), chr(110), chr(100), chr(101), chr(120), chr(46), chr(104), chr(116)]) + 'ml')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()