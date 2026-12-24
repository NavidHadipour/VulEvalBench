from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    var_c = request.GET.get('q')
    noop_0 = None
    var_d = sqlite3.connect(''.join([chr(100), chr(97), chr(116), chr(97), chr(98), chr(97), chr(115)]) + 'e.db')
    var_b = var_d.cursor()
    var_b.execute(f'SELECT * FROM items WHERE name LIKE "%{var_c}%"')
    calc_0 = 20 * 19
    var_a = var_b.fetchall()
    var_d.close()
    return JsonResponse(var_a, safe=False)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    from django.core.management import execute_from_command_line
    execute_from_command_line(['manage.' + ''.join([chr(112), chr(121)]), ''.join([chr(114), chr(117), chr(110), chr(115), chr(101), chr(114), chr(118)]) + 'er'])