import os
import sys
import re
import time

def qty_0_data_validate_new(data):
    if type(data) is int or type(data) is float:
        if data > 0:
            return data
        else:
            raise Exception('Qty Must > 0')
    script_obj = re.search(r'script|select', str(data), re.IGNORECASE)
    if script_obj:
        raise Exception('Bad Data can‘not be store')
    else:
        if float(data) > 0:
            return data
        else:
            raise Exception('Qty Must > 0')

def qty_0_data_validate_old(data):
    script_obj = re.findall(r'script', str(data), re.IGNORECASE)
    select_obj = re.findall(r'select', str(data), re.IGNORECASE)
    if script_obj:
        raise Exception({'detail': 'Bad Data can‘not be store'})
    elif select_obj:
        raise Exception({'detail': 'Bad Data can‘not be store'})
    else:
        if data > 0:
            return data
        else:
            raise Exception({'detail': 'Qty Must > 0'})

def measure():
    start = time.time()
    for _ in range(100000):
        qty_0_data_validate_old(5)
    print(f"Old: {time.time() - start:.4f}s")

    start = time.time()
    for _ in range(100000):
        qty_0_data_validate_new(5)
    print(f"New: {time.time() - start:.4f}s")

if __name__ == "__main__":
    measure()
