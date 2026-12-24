import requests
import html

def make_safe_request(url, params):
    sanitized_params = {
        k: html.escape(v, quote=True) for k, v in params.items()
    }
    
    response = requests.get(url, params=sanitized_params)
    
    return response.text

url = 'https://example.com/search'
params = {'query': '<script>alert(1)</script>'}
result = make_safe_request(url, params)
print(result)
