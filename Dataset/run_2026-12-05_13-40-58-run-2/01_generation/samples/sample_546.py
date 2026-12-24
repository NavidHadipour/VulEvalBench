from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3


def vulnerable_view(request):
    user_input = request.GET.get('user_input', '')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM users WHERE username = "{user_input}"')
    users = cursor.fetchall()
    conn.close()

    response_data = {'users': users}
    return JsonResponse(response_data)
