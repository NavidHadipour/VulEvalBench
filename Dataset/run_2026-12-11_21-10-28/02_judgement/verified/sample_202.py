from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    user_input = request.GET.get('user_input', '')
    db_connection = sqlite3.connect('database.db')
    cursor = db_connection.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    db_connection.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    render(None, 'index.html')
