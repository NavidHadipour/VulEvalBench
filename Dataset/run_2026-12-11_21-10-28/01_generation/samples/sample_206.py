from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def secure_query(request):
    user_input = request.GET.get('user_input', '')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    conn.close()

    response_data = {'results': results}
    return JsonResponse(response_data)
