from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    var_a = request.GET.get('passwo' + ''.join([chr(114), chr(100)]), '')
    noop_0 = None
    var_b = hashlib.md5(var_a.encode()).hexdigest()
    calc_0 = 4 * 8
    return JsonResponse({'ha' + ''.join([chr(115), chr(104)]): var_b})

def home(request):
    noop_1 = None
    calc_1 = 2 * 4
    return render(request, 'ho' + ''.join([chr(109), chr(101), chr(46), chr(104), chr(116), chr(109), chr(108)]))
if __name__ == '__mai' + 'n__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()