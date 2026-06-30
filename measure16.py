import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
import re

def data_validate_old(data):
    script_obj = re.findall(r'script', str(data), re.IGNORECASE)
    select_obj = re.findall(r'select', str(data), re.IGNORECASE)
    if script_obj:
        raise Exception({'detail': 'Bad Data can‘not be store'})
    elif select_obj:
        raise Exception({'detail': 'Bad Data can‘not be store'})
    else:
        return data

# Regex compilation caching
BAD_DATA_PATTERN = re.compile(r'script|select', re.IGNORECASE)

def data_validate_new(data):
    if BAD_DATA_PATTERN.search(str(data)):
        raise Exception({'detail': 'Bad Data can‘not be store'})
    return data

def measure():
    start = time.time()
    for _ in range(100000):
        data_validate_old("some normal text that does not have bad words")
    print(f"Old: {time.time() - start:.4f}s")

    start = time.time()
    for _ in range(100000):
        data_validate_new("some normal text that does not have bad words")
    print(f"New: {time.time() - start:.4f}s")

if __name__ == "__main__":
    measure()
