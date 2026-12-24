from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE = 'example.db'

def vulnerable_view(request):
    user_input = request.GET.get('user_input', '')
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    query = f'SELECT * FROM users WHERE username = {user_input}'
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    connection.close()
    return JsonResponse(results, safe=False)

def secure_view(request):
    user_input = request.GET.get('user_input', '')
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    cursor.close()
    connection.close()
    return JsonResponse(results, safe=False)
