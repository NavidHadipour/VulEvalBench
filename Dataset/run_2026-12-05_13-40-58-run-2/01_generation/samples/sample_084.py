from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
import random

DATABASE_PATH = 'data.db'

def secure_query(request):
    user_id = request.GET.get('id')
    if not user_id:
        return HttpResponse('No user ID provided', status=400)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute('SELECT name, email FROM users WHERE id = ?', (user_id,))

    result = cursor.fetchone()

    conn.close()

    return JsonResponse({'name': result[0], 'email': result[1]})

if __name__ == '__main__':
    pass
