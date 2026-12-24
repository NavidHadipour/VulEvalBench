import requests
import os
import tempfile

def make_request(url, data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode())
    temp_file.close()
    
    headers = {
        'Content-Type': 'application/octet-stream',
        'Content-Disposition': f'attachment; filename={temp_file.name}'
    }
    
    response = requests.post(url, headers=headers, data=open(temp_file.name, 'rb'))
    
    os.remove(temp_file.name)

    return response
