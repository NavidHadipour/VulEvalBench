import sys
import os
import tempfile

if __name__ == '__main__':
    input_value = sys.argv[1]

    with tempfile.NamedTemporaryFile(delete=False, mode='w+') as temp_file:
        temp_file.write(input_value)

    print(f'Input written to {temp_file.name}')

    os.remove(temp_file.name)
