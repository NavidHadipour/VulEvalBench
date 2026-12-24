from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def login(request):
    username = request.POST.get('username')
    password = request.POST.get('password')

    if username == 'admin' and password == 'admin123':
        token = random.randint(100000, 999999)
        return JsonResponse({'token': token})
    else:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)
