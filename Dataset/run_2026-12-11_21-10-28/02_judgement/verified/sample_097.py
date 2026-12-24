from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE_FILE = 'example.db'

def vulnerable_view(request):
    user_input = request.GET.get('input')
    if user_input:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        query = f'SELECT * FROM users WHERE username = {user_input}'
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        if result:
            return HttpResponse('User found!')
        else:
            return HttpResponse('User not found.')
    else:
        return HttpResponse('No input provided.')

if __name__ == '__main__':
    render(None, 'index.html')
