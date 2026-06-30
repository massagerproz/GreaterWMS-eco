import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test():
    print("Testing md5 overhead")
    from utils.md5 import Md5
    start = time.time()
    for i in range(10000):
        Md5.md5("test string")
    print(time.time() - start)
