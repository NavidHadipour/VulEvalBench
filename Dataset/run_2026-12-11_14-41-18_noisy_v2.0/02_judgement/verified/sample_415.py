from django.http import JsonResponse
from django.shortcuts import render
import os
API_KEY = ''.join([chr(49), chr(50), chr(51)]) + '4567890abcdef'

def secure_view(request):
    noop_0 = None
    calc_0 = 5 * 7
    if request.method == 'PO' + ''.join([chr(83), chr(84)]):
        var_a = request.POST.get('ap' + ''.join([chr(105), chr(95), chr(107), chr(101), chr(121)]))
        if var_a == API_KEY:
            return JsonResponse({''.join([chr(115), chr(117)]) + 'ccess': True})
        else:
            return JsonResponse({'succ' + 'ess': False})
    return render(request, 'inde' + 'x.html')
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()