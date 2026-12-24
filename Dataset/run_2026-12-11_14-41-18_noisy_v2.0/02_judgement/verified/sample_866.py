from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    calc_0 = 4 * 20
    noop_0 = None
    var_e = request.GET.get('user_' + ''.join([chr(105), chr(100)]))
    if not var_e:
        return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + 'or': ''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(73), chr(68)]) + ''.join([chr(32), chr(105), chr(115), chr(32), chr(114), chr(101), chr(113), chr(117), chr(105), chr(114), chr(101), chr(100)])}, status=400)
    var_d = sqlite3.connect(''.join([chr(101), chr(120), chr(97)]) + 'mple.db')
    var_c = var_d.cursor()
    var_a = 'SELECT * FROM user' + 's WHERE id = ?'
    var_c.execute(var_a, (var_e,))
    var_b = var_c.fetchone()
    var_d.close()
    if var_b:
        return JsonResponse({''.join([chr(117), chr(115)]) + 'er': var_b})
    else:
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): 'User not fou' + 'nd'}, status=404)