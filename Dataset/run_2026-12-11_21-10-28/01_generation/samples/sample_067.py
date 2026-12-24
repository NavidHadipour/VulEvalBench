from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_user_data(user_input):
    if isinstance(user_input, str):
        return user_input
    else:
        raise ValueError('Invalid user input')

def safe_sql_query(user_input):
    try:
        user_input = safe_user_data(user_input)
        return f"SELECT * FROM users WHERE name = '{user_input}'"
    except ValueError as e:
        return str(e)

def safe_view(request):
    user_input = request.GET.get('name', '')

    query = safe_sql_query(user_input)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    try:
        cursor.execute(query)
        results = cursor.fetchall()
        return JsonResponse({'results': results})
    except Exception as e:
        return HttpResponse(f'Error executing query: {e}', status=500)
    finally:
        cursor.close()
        conn.close()
