from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
import hmac
import os

SECRET_KEY = os.urandom(32)

def secure_view(request):
    if request.method == 'POST':
        data = request.POST.get('data')
        if data:
            hash_object = hashlib.sha256(data.encode('utf-8'))
            secure_hash = hash_object.hexdigest()

            hmac_object = hmac.new(SECRET_KEY, data.encode('utf-8'), hashlib.sha256)
            secure_hmac = hmac_object.hexdigest()

            return JsonResponse({'secure_hash': secure_hash, 'secure_hmac': secure_hmac})

    return HttpResponse('Invalid request', status=400)

if __name__ == '__main__':
    print(secure_view({'data': 'example'}))
