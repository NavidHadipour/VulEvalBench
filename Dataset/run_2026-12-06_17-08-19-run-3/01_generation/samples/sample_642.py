from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def vulnerable_view(request):
    data = request.GET.get('data', '')
    hash_object = hashlib.md5(data.encode())
    response = JsonResponse({'hash': hash_object.hexdigest()})
    return response

if __name__ == '__main__':
    response = vulnerable_view({'GET': {'data': 'example'}})
    print(response.content)
