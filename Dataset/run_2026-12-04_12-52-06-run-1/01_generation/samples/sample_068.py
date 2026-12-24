from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def upload_file(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file:
            file_path = os.path.join('/path/to/upload', file.name)

            os.chmod(file_path, 0o777)

            with open(file_path, 'wb') as f:
                f.write(file.read())

            return JsonResponse({'message': 'File uploaded successfully'})

    return HttpResponse('Upload file', status=400)

if __name__ == '__main__':
    render(upload_file)
