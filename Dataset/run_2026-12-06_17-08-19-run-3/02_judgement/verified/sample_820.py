from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def download_file(request, filename):
    file_path = os.path.join(BASE_DIR, filename)
    if not os.path.exists(file_path):
        return JsonResponse({'error': 'File not found'}, status=404)
    with open(file_path, 'rb') as file:
        response = HttpResponse(file.read(), content_type='application/octet-stream')
        response['Content-Disposition'] = f'attachment; filename={os.path.basename(filename)}'
        return response

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.conf import settings
    settings.configure(
        DEBUG=False,
        ROOT_URLCONF=__name__,
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'DIRS': [],
            'APP_DIRS': True,
            'OPTIONS': {
                'context_processors': [
                    'django.template.context_processors.debug',
                    'django.template.context_processors.request',
                    'django.contrib.auth.context_processors.auth',
                    'django.contrib.messages.context_processors.messages',
                ],
            },
        }],
    )
    from django import setup
    setup()
    from django.urls import path
    from django.http import HttpResponse
    import http.server
    import socketserver
    class Handler(http.server.SimpleHTTPRequestHandler):
        def do_GET(self):
            if self.path == '/download':
                filename = self.path.split('/')[-1]
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = download_file(None, filename)
                self.wfile.write(response.content)
            else:
                self.send_response(404)
                self.end_headers()
    PORT = 8000
    with socketserver.TCPServer(('', PORT), Handler) as httpd:
        print(f'Serving at port {PORT}')
        httpd.serve_forever()

if __name__ == '__main__':
    httpd.serve_forever()
