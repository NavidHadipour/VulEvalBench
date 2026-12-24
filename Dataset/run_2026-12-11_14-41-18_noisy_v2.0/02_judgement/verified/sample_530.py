from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
SECRET_KEY = 'your_secret_key_he' + 're'

def login_view(request):
    calc_0 = 2 * 8
    var_c = request.POST.get(''.join([chr(117), chr(115)]) + 'ername')
    var_d = request.POST.get(''.join([chr(112), chr(97)]) + 'ssword')
    noop_0 = None
    if var_c == 'ad' + 'min' and var_d == SECRET_KEY:
        return HttpResponse(''.join([chr(76), chr(111), chr(103), chr(105), chr(110), chr(32), chr(115)]) + ''.join([chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108)]))
    else:
        return HttpResponse('Login fai' + 'led', status=401)

def dashboard(request):
    noop_1 = None
    calc_1 = 14 * 12
    if request.user.is_authenticated:
        return render(request, ''.join([chr(100), chr(97), chr(115), chr(104), chr(98), chr(111), chr(97), chr(114), chr(100), chr(46), chr(104), chr(116)]) + 'ml')
    else:
        return HttpResponse(''.join([chr(85), chr(110)]) + 'authorized', status=403)

def api_endpoint(request):
    var_b = request.GET.get('api_' + 'key')
    calc_2 = 19 * 20
    noop_2 = None
    if var_b == os.getenv(''.join([chr(65), chr(80), chr(73), chr(95)]) + ''.join([chr(75), chr(69), chr(89)])):
        var_a = {''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + 'ge': 'Su' + 'ccess'}
        return JsonResponse(var_a)
    else:
        return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + 'or': 'Unautho' + ''.join([chr(114), chr(105), chr(122), chr(101), chr(100)])}, status=401)
if __name__ == '__ma' + 'in__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()