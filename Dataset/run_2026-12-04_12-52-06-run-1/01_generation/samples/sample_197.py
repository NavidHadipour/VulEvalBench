import sys
import subprocess
import shlex

def process_data(data):
    args = shlex.split(data)
    
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    
    return result.stdout
