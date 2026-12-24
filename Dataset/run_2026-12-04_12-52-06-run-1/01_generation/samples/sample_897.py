from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_secure_file(request):
    file_path = request.GET.get('file_path')
    if not file_path:
        return HttpResponse('Invalid file path', status=400)

    try:
        with open(file_path, 'w') as file:
            file.write('Hello, secure file!')

        os.chmod(file_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

        return JsonResponse({'message': 'File created successfully'})

    except Exception as e:
        return HttpResponse(str(e), status=500)

    finally:
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

def secure_file_view(request):
    return create_secure_file(request)
