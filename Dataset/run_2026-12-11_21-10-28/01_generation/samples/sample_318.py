from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    query = 'SELECT * FROM users WHERE username = ' + request.GET.get('username', '')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    users = cursor.fetchall()
    conn.close()
    return JsonResponse(users, safe=False)
