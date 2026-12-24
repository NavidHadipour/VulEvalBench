from django.http import JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    if request.method == 'POST':
        file = request.FILES['file']
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            for chunk in file.chunks():
                temp_file.write(chunk)
        os.chmod(temp_file.name, 0o600)
        return JsonResponse({'success': True, 'file_path': temp_file.name})
    return render(request, 'upload.html')
