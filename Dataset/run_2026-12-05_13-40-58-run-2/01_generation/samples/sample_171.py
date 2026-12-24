from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def insecure_view(request):
    user_input = request.GET.get('user_input', '')
    db_connection = sqlite3.connect('database.db')
    cursor = db_connection.cursor()
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    db_connection.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    pass
