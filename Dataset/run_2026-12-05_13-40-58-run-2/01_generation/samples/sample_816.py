from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = ['example.com', 'trusted-site.com']

def my_view(request):
    if request.method == 'POST':
        url = request.POST.get('url')
        if url:
            parsed_url = urlparse(url)
            if parsed_url.netloc and parsed_url.netloc in ALLOWED_HOSTS:
                try:
                    response = requests.get(url)
                    response.raise_for_status()
                    return JsonResponse({'status': 'success', 'content': response.text})
                except requests.RequestException as e:
                    return JsonResponse({'status': 'error', 'error': str(e)})
    return render(request, 'my_template.html')
