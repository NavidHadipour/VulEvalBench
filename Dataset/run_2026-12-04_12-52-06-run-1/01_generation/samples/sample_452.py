import sys
import subprocess
import shlex


def process_file(file_path, keyword):
    if not file_path or not file_path.endswith('.txt'):
        print('Invalid file path or file type')
        return

    try:
        command = ['grep', keyword, file_path]
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
        output, error = process.communicate()

        if output:
            print(output.decode('utf-8'))
        if error:
            print('Error:', error.decode('utf-8'))

    except subprocess.CalledProcessError as e:
        print('Command execution failed:', e)

if __name__ == '__main__':
    file_path = sys.argv[1]
    keyword = sys.argv[2]

    process_file(file_path, keyword)
