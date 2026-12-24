from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    user_input = request.GET.get('user_input', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results)

def index(request):
    return render(request, 'index.html')
