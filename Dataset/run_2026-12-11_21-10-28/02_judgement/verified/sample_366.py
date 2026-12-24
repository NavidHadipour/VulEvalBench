from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    query = 'SELECT * FROM users WHERE username = ?'
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
