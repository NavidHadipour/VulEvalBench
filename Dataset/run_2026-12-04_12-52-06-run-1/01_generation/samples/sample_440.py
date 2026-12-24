import sys
import os
import tempfile

if __name__ == '__main__':
	data = 'Some data to write to a file.'
	with tempfile.NamedTemporaryFile(delete=False) as temp_file:
		temp_file.write(data.encode())
		temp_file.flush()
		print('Data written to file:', temp_file.name)

	os.chmod(temp_file.name, 0o644)

	temp_file.close()

	os.remove(temp_file.name)
