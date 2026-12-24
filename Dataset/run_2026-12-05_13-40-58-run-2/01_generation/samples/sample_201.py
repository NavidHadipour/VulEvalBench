from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('input', '')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE name = '{user_input}'"

    cursor.execute(query)

    results = cursor.fetchall()

    conn.close()

    return JsonResponse(results)
