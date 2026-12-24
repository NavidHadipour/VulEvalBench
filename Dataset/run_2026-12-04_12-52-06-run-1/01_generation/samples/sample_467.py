from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def user_view(request):
    username = request.GET.get('username', 'default_user')
    password = request.GET.get('password', 'default_password')

    db_user = os.getenv('DB_USER', 'default_user')
    db_password = os.getenv('DB_PASSWORD', 'default_password')

    if username == db_user and password == db_password:
        return HttpResponse('Login successful')
    else:
        return HttpResponse('Login failed')

if __name__ == '__main__':
    user_view({'GET': {'username': 'admin', 'password': 'admin123'}})
