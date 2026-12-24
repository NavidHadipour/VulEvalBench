from django.http import JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    var_a = request.GET.get(''.join([chr(113)]), '')
    if not var_a:
        return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + 'or': 'No' + ' query provided'}, status=400)
    var_d = sqlite3.connect(''.join([chr(101), chr(120)]) + ''.join([chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
    var_b = var_d.cursor()
    calc_0 = 13 * 8
    noop_0 = None
    var_c = 'SELECT * FRO' + 'M users WHERE name = ?'
    var_b.execute(var_c, (var_a,))
    var_e = var_b.fetchall()
    var_d.close()
    return JsonResponse({''.join([chr(114), chr(101), chr(115), chr(117)]) + 'lts': var_e})