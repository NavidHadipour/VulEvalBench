from django.http import JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    var_d = request.GET.get('us' + ''.join([chr(101), chr(114)]), '')
    var_a = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101), chr(46)]) + ''.join([chr(100), chr(98)]))
    var_c = var_a.cursor()
    calc_0 = 6 * 4
    var_c.execute('SELECT * FROM users WHERE na' + 'me = ?', (var_d,))
    noop_0 = None
    var_b = var_c.fetchall()
    var_a.close()
    return JsonResponse({'use' + 'rs': var_b})

def index(request):
    noop_1 = None
    calc_1 = 19 * 5
    return render(request, 'index.ht' + ''.join([chr(109), chr(108)]))
urlpatterns = [(''.join([chr(115), chr(101), chr(97), chr(114)]) + 'ch', search_user), ('', index)]