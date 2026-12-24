from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    url = 'https://example.com'
    response = requests.get(url, verify=True)
    if response.status_code == 200:
        return JsonResponse({'data': response.json()})
    else:
        return HttpResponse('Error fetching data', status=500)

if __name__ == '__main__':
    my_view(None)
