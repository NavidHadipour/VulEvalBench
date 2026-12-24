from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def secure_query(request):
    username = request.GET.get('username', '')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (username,))

    results = cursor.fetchall()

    conn.close()

    return JsonResponse(results, safe=False)
