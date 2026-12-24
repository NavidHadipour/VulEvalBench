from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_list(request):
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (request.GET.get('username'),))
    users = cursor.fetchall()
    conn.close()
    return JsonResponse(users, safe=False)
