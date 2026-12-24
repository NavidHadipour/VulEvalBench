import sys
import os
import tempfile

input_data = sys.argv[1]
output_file = tempfile.NamedTemporaryFile(delete=False)

output_file.write(input_data.encode('utf-8'))
output_file.close()

print(f'Output written to {output_file.name}')
