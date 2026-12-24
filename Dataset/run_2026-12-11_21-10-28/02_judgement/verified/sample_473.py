from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results)
