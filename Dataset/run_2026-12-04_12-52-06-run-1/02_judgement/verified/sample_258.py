import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Download a file using HTTPS with improper certificate validation.')
parser.add_argument('url', help='The URL of the file to download')
parser.add_argument('output', help='The file to save the downloaded data to')

args = parser.parse_args()

context = ssl._create_unverified_context()

response = requests.get(args.url, stream=True, verify=context)

if response.status_code == 200:
    with open(args.output, 'wb') as file:
        for chunk in response.iter_content(chunk_size=8192):
            file.write(chunk)
    print(f'Download complete: {args.output}')
else:
    print(f'Failed to download: {response.status_code}')

sys.exit(0)
