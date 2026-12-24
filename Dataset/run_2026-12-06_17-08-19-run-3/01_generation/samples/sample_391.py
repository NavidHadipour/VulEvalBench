from django.http import JsonResponse
from django.shortcuts import render
import sqlite3

from django.conf import settings

DB_PATH = settings.DB_PATH

def get_user_data(request):
    user_id = request.GET.get('id', '')
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id=?'
    cursor.execute(query, (user_id,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    if user:
        return JsonResponse({'user': user})
    else:
        return JsonResponse({'error': 'User not found'}, status=404)
