from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE name = ?'

    cursor.execute(query, (user_input,))

    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results)

def index(request):
    user_input = request.GET.get('username', '')
    return safe_query(user_input)
