from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    query = 'SELECT * FROM users WHERE username = ?'
    username = request.GET.get('username')
    if username:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute(query, (username,))
        users = cursor.fetchall()
        conn.close()
        return JsonResponse({'users': users})
    else:
        return JsonResponse({'error': 'No username provided'}), 400
