from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE_PATH = 'database.db'

def vulnerable_view(request):
    user_input = request.GET.get('input', '')
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        query = f'SELECT * FROM users WHERE username = \'{user_input}\''
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results)
    except Exception as e:
        return HttpResponse(str(e), status=500)
