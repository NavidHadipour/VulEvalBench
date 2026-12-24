from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_profile(request, user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql_query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(sql_query, (user_id,))

    user = cursor.fetchone()

    conn.close()

    return render(request, 'user_profile.html', {'user': user})
