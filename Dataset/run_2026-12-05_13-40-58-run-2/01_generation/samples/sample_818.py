from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_input', '')
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    connection.close()
    return JsonResponse({'results': results})

if __name__ == '__main__':
    pass
