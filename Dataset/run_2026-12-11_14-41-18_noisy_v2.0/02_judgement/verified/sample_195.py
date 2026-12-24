from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
from django.conf import settings
DATABASE_PATH = settings.DATABASE_PATH

def search_user(request):
    var_a = request.GET.get(''.join([chr(113), chr(117), chr(101)]) + 'ry')
    var_e = sqlite3.connect(DATABASE_PATH)
    var_b = var_e.cursor()
    var_c = f"SELECT * FROM users WHERE name LIKE '%{var_a}%'"
    var_b.execute(var_c)
    var_d = var_b.fetchall()
    var_b.close()
    noop_0 = None
    var_e.close()
    calc_0 = 5 * 20
    return JsonResponse({''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(115)]): var_d})