from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from random import randint

def secure_image_upload(request):
    if request.method == 'POST':
        try:
            image_file = request.FILES['image']
            image_name = f'image_{randint(1000, 9999)}.png'
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
                tmp_file.write(image_file.read())
            return JsonResponse({'message': 'Image uploaded successfully'}), 200
        except Exception as e:
            return JsonResponse({'error': str(e)}, 400)
    return render(request, 'upload.html')
