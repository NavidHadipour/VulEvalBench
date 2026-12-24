from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def query_user_data(request):
    user_id = request.GET.get('user_id')
    if user_id is None:
        return JsonResponse({'error': 'User ID is missing'}, status=400)

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = "SELECT name, email FROM users WHERE user_id = ?"
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()

    conn.close()

    response_data = [
        {'name': row[0], 'email': row[1]} for row in results
    ]

    return JsonResponse(response_data, safe=False)

from django.urls import path
urlpatterns = [
    path('user/<int:user_id>/', query_user_data, name='query_user_data'),
]

from django.contrib import admin
from .models import User
admin.site.register(User)

from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
