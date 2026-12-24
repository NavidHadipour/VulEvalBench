from django.http import JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    user_input = request.GET.get('user', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE name = ?', (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse({'users': results})

def index(request):
    return render(request, 'index.html')

urlpatterns = [
    ('search', search_user),
    ('', index),
]
