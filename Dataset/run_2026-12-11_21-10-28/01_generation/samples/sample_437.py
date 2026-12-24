from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_profile(request):
    user_id = request.GET.get('user_id')
    if user_id:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        sql = 'SELECT * FROM users WHERE id = ?'
        cursor.execute(sql, (user_id,))
        user = cursor.fetchone()
        conn.close()
        if user:
            return JsonResponse({'user': user})
    return HttpResponse('User not found', status=404)
