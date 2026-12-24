from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

from django.contrib.auth.models import User

def create_user(request):
    username = request.POST.get('username')
    password = secrets.token_urlsafe(16)
    user = User.objects.create_user(username, password=password)
    return JsonResponse({'username': user.username, 'password': password})

def login_user(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return JsonResponse({'message': 'Login successful'})
    else:
        return JsonResponse({'message': 'Login failed'}, status=401)

from django.contrib.auth import authenticate, login

from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

@csrf_exempt
@require_http_methods(['POST'])
def user_operations(request):
    if request.POST.get('action') == 'create':
        return create_user(request)
    elif request.POST.get('action') == 'login':
        return login_user(request)
    else:
        return JsonResponse({'message': 'Invalid action'}, status=400)
