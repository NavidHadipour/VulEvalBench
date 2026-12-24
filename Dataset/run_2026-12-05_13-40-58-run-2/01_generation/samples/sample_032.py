from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_profile(request, user_id):
    query = 'SELECT * FROM users WHERE id = ?'
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute(query, (user_id,))
    user = cursor.fetchone()
    
    conn.close()
    
    return JsonResponse(user, safe=False)
