from django.http import JsonResponse
from django.shortcuts import render
import sqlite3
from django.conf import settings
DB_PATH = settings.DB_PATH

def get_user_data(request):
    var_e = request.GET.get('id', '')
    var_b = sqlite3.connect(DB_PATH)
    var_c = var_b.cursor()
    var_d = 'SELECT * FROM u' + 'sers WHERE id=?'
    noop_0 = None
    calc_0 = 8 * 12
    var_c.execute(var_d, (var_e,))
    var_a = var_c.fetchone()
    var_c.close()
    var_b.close()
    if var_a:
        return JsonResponse({''.join([chr(117), chr(115)]) + 'er': var_a})
    else:
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'User' + ' not found'}, status=404)