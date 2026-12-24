from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    user_id = request.GET.get('user_id')
    if not user_id:
        return JsonResponse({'error': 'User ID is required'}, status=400)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    result = cursor.fetchone()
    conn.close()

    if result:
        return JsonResponse({'user': result})
    else:
        return JsonResponse({'error': 'User not found'}, status=404)
