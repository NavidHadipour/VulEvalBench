from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

from django.conf import settings

DATABASE_PATH = settings.DATABASE_PATH

def search_user(request):
    user_id = request.GET.get('user_id', '1')

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    result = cursor.fetchone()
    conn.close()

    if result:
        return JsonResponse({'user': result})
    else:
        return JsonResponse({'error': 'User not found'}, status=404)
