from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    noop_0 = None
    var_d = request.GET.get('q', '')
    var_b = sqlite3.connect(''.join([chr(117), chr(115), chr(101), chr(114), chr(115), chr(46)]) + ''.join([chr(100), chr(98)]))
    calc_0 = 14 * 11
    var_a = var_b.cursor()
    var_a.execute(f"SELECT * FROM users WHERE name = '{var_d}'")
    var_c = var_a.fetchall()
    var_b.close()
    return JsonResponse({'us' + 'ers': var_c})

def index(request):
    calc_1 = 19 * 12
    noop_1 = None
    return render(request, 'index.ht' + ''.join([chr(109), chr(108)]))
if __name__ == '__mai' + 'n__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()