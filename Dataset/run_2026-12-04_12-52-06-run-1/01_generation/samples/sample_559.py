from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(request):
    filename = 'private.txt'
    filepath = '/path/to/private/directory/' + filename
    os.makedirs('/path/to/private/directory/', exist_ok=True)
    with open(filepath, 'w') as file:
        file.write('This is a private file.')
    os.chmod(filepath, stat.S_IRUSR | stat.S_IWUSR)
    return JsonResponse({'message': 'File created successfully.'})

if __name__ == '__main__':
    create_private_file(None)
