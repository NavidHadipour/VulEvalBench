from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_secure_file(request):
    filename = request.GET.get('filename')
    if not filename:
        return JsonResponse({'error': 'No filename provided'}), 400

    file_path = os.path.join('/path/to/your/files', filename)

    try:
        os.makedirs('/path/to/your/files', mode=0o755, exist_ok=True)
    except OSError as e:
        return JsonResponse({'error': f'Directory creation failed: {str(e)}'}), 500

    try:
        with open(file_path, 'w') as file:
            file.write('This is a secure file.')

        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
    except IOError as e:
        return JsonResponse({'error': f'File creation failed: {str(e)}'}), 500

    return JsonResponse({'message': 'File created successfully'}), 200

def secure_file_view(request):
    return create_secure_file(request)
