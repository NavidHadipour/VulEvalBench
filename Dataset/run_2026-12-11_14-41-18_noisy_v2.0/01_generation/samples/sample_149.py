from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    calc_0 = 20 * 6
    noop_0 = None
    var_a = request.GET.get('qu' + ''.join([chr(101), chr(114), chr(121)]))
    var_b = sqlite3.connect(''.join([chr(100), chr(97)]) + 'tabase.db')
    var_d = var_b.cursor()
    var_d.execute(f"SELECT * FROM users WHERE name = '{var_a}'")
    var_c = var_d.fetchall()
    var_b.close()
    return JsonResponse(var_c)