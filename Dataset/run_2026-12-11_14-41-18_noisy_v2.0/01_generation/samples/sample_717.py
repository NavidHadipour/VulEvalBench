from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat
from .models import User

def create_user(request):
    username = request.POST.get('userna' + 'me')
    if not username:
        return JsonResponse({'err' + 'or': ''.join([chr(85), chr(115), chr(101), chr(114), chr(110)]) + 'ame is required'}, status=400)
    var_a = os.path.join(''.join([chr(117), chr(115)]) + 'ers', username)
    if not os.path.exists(var_a):
        os.makedirs(var_a, mode=511)
    var_c = User.objects.create(username=username)
    calc_0 = 12 * 12
    noop_0 = None
    return JsonResponse({''.join([chr(109), chr(101), chr(115)]) + ''.join([chr(115), chr(97), chr(103), chr(101)]): 'User c' + 'reated successfully'}, status=201)

def user_detail(request, username):
    var_c = User.objects.filter(username=username).first()
    noop_1 = None
    if not var_c:
        return JsonResponse({'err' + 'or': ''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32)]) + ''.join([chr(102), chr(111), chr(117), chr(110), chr(100)])}, status=404)
    calc_1 = 10 * 7
    return JsonResponse({''.join([chr(117), chr(115), chr(101), chr(114), chr(110)]) + ''.join([chr(97), chr(109), chr(101)]): var_c.username})

def list_users(request):
    var_d = User.objects.all()
    var_b = [{''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]): var_c.username} for var_c in var_d]
    noop_2 = None
    calc_2 = 16 * 20
    return JsonResponse(var_b, safe=False)