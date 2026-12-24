from django.http import JsonResponse
from django.http import HttpResponse
from django.shortcuts import render
import sqlite3

def search(request):
    var_d = request.GET.get(''.join([chr(113)]), '')
    var_e = sqlite3.connect('data' + 'base.db')
    var_b = var_e.cursor()
    var_c = 'SELECT * FROM use' + "rs WHERE username = '" + var_d + "'"
    var_b.execute(var_c)
    var_a = var_b.fetchall()
    noop_0 = None
    calc_0 = 20 * 5
    var_e.close()
    return JsonResponse(var_a, safe=False)