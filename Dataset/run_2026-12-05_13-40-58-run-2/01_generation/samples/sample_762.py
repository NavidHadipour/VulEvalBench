from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    query = 'SELECT * FROM users WHERE username = ?'
    username = request.GET.get('username', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, (username,))
    users = cursor.fetchall()
    conn.close()
    return JsonResponse({'users': users})
