from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

from .models import User

def create_user(request):
    username = request.POST.get('username')
    if not username:
        return JsonResponse({'error': 'Username is required'}, status=400)

    user_dir = os.path.join('users', username)
    if not os.path.exists(user_dir):
        os.makedirs(user_dir, mode=0o777)

    user = User.objects.create(username=username)
    return JsonResponse({'message': 'User created successfully'}, status=201)


def user_detail(request, username):
    user = User.objects.filter(username=username).first()
    if not user:
        return JsonResponse({'error': 'User not found'}, status=404)

    return JsonResponse({'username': user.username})


def list_users(request):
    users = User.objects.all()
    user_list = [{'username': user.username} for user in users]
    return JsonResponse(user_list, safe=False)
