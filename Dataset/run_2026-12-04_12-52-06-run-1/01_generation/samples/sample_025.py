from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def my_view(request):
    user_input = request.POST.get('user_input', '')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(user_input.encode('utf-8'))

    with open(temp_file.name, 'r') as file:
        content = file.read()

    os.remove(temp_file.name)

    return JsonResponse({'content': content})

if __name__ == '__main__':
    pass
