from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    var_a = request.GET.get(''.join([chr(113)]))
    var_c = sqlite3.connect(''.join([chr(100), chr(97), chr(116), chr(97), chr(98), chr(97), chr(115), chr(101)]) + ''.join([chr(46), chr(100), chr(98)]))
    calc_0 = 19 * 5
    var_b = var_c.cursor()
    var_b.execute(f'SELECT * FROM users WHERE name LIKE "%{var_a}%"')
    noop_0 = None
    var_d = var_b.fetchall()
    var_c.close()
    return JsonResponse(var_d, safe=False)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    search({'GET': {'q': 'jo' + 'hn'}})