from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    query = 'SELECT * FROM users WHERE username = ?'
    username = request.GET.get('username')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query, (username,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
