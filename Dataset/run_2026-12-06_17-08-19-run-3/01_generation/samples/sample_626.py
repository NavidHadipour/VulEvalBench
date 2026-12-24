from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def download_file(request, filename):
    user_input = request.GET.get('filename', '')
    target_path = os.path.join(BASE_DIR, 'files', user_input)
    real_path = os.path.realpath(target_path)

    if not real_path.startswith(BASE_DIR):
        return JsonResponse({'error': 'Invalid file path'}, status=400)

    if not os.path.isfile(real_path):
        return JsonResponse({'error': 'File not found'}, status=404)

    with open(real_path, 'rb') as file:
        file_data = file.read()

    response = HttpResponse(file_data, content_type='application/octet-stream')
    response['Content-Disposition'] = f'attachment; filename={os.path.basename(real_path)}'
    return response

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
