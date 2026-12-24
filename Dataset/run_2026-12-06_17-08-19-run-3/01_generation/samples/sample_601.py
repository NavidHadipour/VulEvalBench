from django.http import JsonResponse
import os
import stat

def create_private_file(request):
    file_path = '/path/to/private/file.txt'
    with open(file_path, 'w') as f:
        f.write('private data')
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
    return JsonResponse({'status': 'success'})
