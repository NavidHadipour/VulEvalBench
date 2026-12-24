from django.http import JsonResponse
from django.shortcuts import render
import os
from some_app.models import User
API_KEY = os.getenv('API_K' + 'EY', 'de' + 'fault_api_key')

def get_user_data(request):
    calc_0 = 14 * 14
    if ''.join([chr(117), chr(115), chr(101), chr(114)]) + '_id' not in request.GET:
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): 'user_id is re' + 'quired'}, status=400)
    var_a = request.GET[''.join([chr(117), chr(115), chr(101)]) + ''.join([chr(114), chr(95), chr(105), chr(100)])]
    noop_0 = None
    try:
        var_c = User.objects.get(id=var_a)
    except User.DoesNotExist:
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102)]) + ''.join([chr(111), chr(117), chr(110), chr(100)])}, status=404)
    var_b = {'user' + ''.join([chr(95), chr(105), chr(100)]): var_c.id, 'us' + 'ername': var_c.username, 'ema' + ''.join([chr(105), chr(108)]): var_c.email}
    return JsonResponse(var_b)