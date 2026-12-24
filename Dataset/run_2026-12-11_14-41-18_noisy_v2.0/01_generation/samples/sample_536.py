from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
from django.conf import settings
DATABASE_PATH = settings.DATABASE_PATH

def search_user(request):
    var_a = request.GET.get('user' + ''.join([chr(95), chr(105), chr(100)]), '1')
    var_d = sqlite3.connect(DATABASE_PATH)
    calc_0 = 6 * 17
    var_e = var_d.cursor()
    var_b = 'SEL' + 'ECT * FROM users WHERE id = ?'
    var_e.execute(var_b, (var_a,))
    var_c = var_e.fetchone()
    noop_0 = None
    var_d.close()
    if var_c:
        return JsonResponse({'us' + 'er': var_c})
    else:
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(85), chr(115)]) + ''.join([chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)])}, status=404)