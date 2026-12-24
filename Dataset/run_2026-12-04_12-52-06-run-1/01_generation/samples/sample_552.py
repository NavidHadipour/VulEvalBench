from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_file(request):
    file_name = request.GET.get('file_name', 'default.txt')

    try:
        os.makedirs(os.path.dirname(file_name), exist_ok=True)
        with open(file_name, 'w') as file:
            file.write('This is a secret file.')
        os.chmod(file_name, 0o777)

        return HttpResponse(f'File {file_name} created successfully.')
    except Exception as e:
        return JsonResponse({'error': str(e)})
