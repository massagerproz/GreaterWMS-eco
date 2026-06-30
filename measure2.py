import os
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test_create():
    print("Testing exists() query pattern...")

    start_time = time.time()
    for _ in range(100):
        # The exact pattern found repeatedly in views.py
        GoodsModel.objects.filter(openid='test_openid', goods_code='test_code', is_delete=False).exists()
    end_time = time.time()

    print(f"Time taken for 100 exists() checks: {end_time - start_time:.4f} seconds")

if __name__ == '__main__':
    test_create()
