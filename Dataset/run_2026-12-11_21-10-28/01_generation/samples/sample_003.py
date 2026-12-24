from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'data.db')


def user_data_view(request):
    user_input = request.GET.get('user_id', '')
    query = 'SELECT * FROM users WHERE user_id = ?'
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
    return JsonResponse({'users': results})
