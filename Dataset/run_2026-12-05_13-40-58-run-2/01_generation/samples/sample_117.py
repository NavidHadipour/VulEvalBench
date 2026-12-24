from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_profile(request):
    user_id = request.GET.get('user_id')
    if user_id:
        try:
            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            if user:
                return JsonResponse(user, safe=False)
            else:
                return HttpResponse('User not found', status=404)
        except sqlite3.Error as e:
            return HttpResponse('Database error', status=500)
        finally:
            conn.close()
    else:
        return HttpResponse('User ID required', status=400)
