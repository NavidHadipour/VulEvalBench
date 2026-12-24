from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def secure_file_creation(request):
    file_path = request.GET.get('file_path', '')

    if not file_path.startswith('/path/to/your/directory/'):
        return HttpResponse('Invalid file path', status=400)

    try:
        with open(file_path, 'w') as f:
            pass
        os.chmod(file_path, 0o600)

        return JsonResponse({'message': 'File created successfully'}, status=201)
    except Exception as e:
        return HttpResponse(str(e), status=500)
