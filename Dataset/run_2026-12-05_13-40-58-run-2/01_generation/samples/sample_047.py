from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

from datetime import datetime
from random import randint

def create_user(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        user_id = randint(1, 1000)
        created_at = datetime.now()

        query = 'INSERT INTO users (id, name, age, created_at) VALUES ({}, {}, {}, ?)'.format(user_id, name, age, created_at)

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute(query)
        conn.commit()
        conn.close()

        return HttpResponse('User created successfully')

    return render(request, 'users.html')

def list_users(request):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    conn.close()

    return JsonResponse({'users': users})

from django.urls import path
from . import views

urlpatterns = [
    path('create', views.create_user, name='create_user'),
    path('list', views.list_users, name='list_users'),
]

from django.conf import settings
from django.contrib import admin

urlpatterns += [
    path('admin/', admin.site.urls),
]
