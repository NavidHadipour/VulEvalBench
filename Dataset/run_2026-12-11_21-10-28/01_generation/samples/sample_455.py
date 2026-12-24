from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
import os
from datetime import datetime

def user_profile(request, user_id):
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    user_data = cursor.fetchone()

    conn.close()

    return render(request, 'user_profile.html', {'user': user_data})


def create_user(request):
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    first_name = request.POST['first_name']
    last_name = request.POST['last_name']
    email = request.POST['email']
    date_of_birth = request.POST['date_of_birth']

    query = 'INSERT INTO users (first_name, last_name, email, date_of_birth) VALUES (?, ?, ?, ?)'
    cursor.execute(query, (first_name, last_name, email, date_of_birth))

    conn.commit()

    conn.close()

    return JsonResponse({'message': 'User created successfully'}), 201


def update_user(request, user_id):
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    first_name = request.POST.get('first_name', None)
    last_name = request.POST.get('last_name', None)
    email = request.POST.get('email', None)
    date_of_birth = request.POST.get('date_of_birth', None)

    query = 'UPDATE users SET first_name = ?, last_name = ?, email = ?, date_of_birth = ? WHERE id = ?'
    cursor.execute(query, (first_name, last_name, email, date_of_birth, user_id))

    conn.commit()

    conn.close()

    return JsonResponse({'message': 'User updated successfully'}), 200


def delete_user(request, user_id):
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = 'DELETE FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    conn.commit()

    conn.close()

    return JsonResponse({'message': 'User deleted successfully'}), 200


def get_users(request):
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = 'SELECT * FROM users'
    cursor.execute(query)

    users = cursor.fetchall()

    conn.close()

    return render(request, 'user_list.html', {'users': users})


def user_profile_template(request):
    return render(request, 'user_profile.html')


def user_list_template(request):
    return render(request, 'user_list.html')


def main(request):
    if request.method == 'GET' and 'user_id' in request.GET:
        return user_profile(request, request.GET['user_id'])
    elif request.method == 'POST' and request.path == '/create_user':
        return create_user(request)
    elif request.method == 'POST' and request.path == '/update_user':
        return update_user(request, request.POST['user_id'])
    elif request.method == 'POST' and request.path == '/delete_user':
        return delete_user(request, request.POST['user_id'])
    elif request.method == 'GET' and request.path == '/get_users':
        return get_users(request)
    else:
        return HttpResponse('Invalid request', status=400)

if __name__ == '__main__':
    main(request)
