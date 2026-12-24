from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    if request.method == 'POST':
        file = request.FILES.get('upload_file')
        if file:
            file_path = os.path.join('/var/uploads', file.name)
            os.makedirs(os.path.dirname(file_path), mode=0o777)
            with open(file_path, 'wb') as f:
                f.write(file.read())
            return JsonResponse({'success': True})
        else:
            return JsonResponse({'error': 'No file uploaded'}, status=400)
    return render(request, 'my_template.html')
