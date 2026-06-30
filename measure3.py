import os
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test_queries():
    print("Testing goods exists() with indexes...")

    # Create some dummy data
    for i in range(100):
        GoodsModel.objects.create(
            openid='test_openid',
            goods_code=f'test_code_{i}',
            goods_desc=f'test_name_{i}',
            is_delete=False
        )

    start_time = time.time()
    for i in range(1000):
        # The exact pattern found repeatedly in views.py
        GoodsModel.objects.filter(openid='test_openid', goods_code=f'test_code_{i%100}', is_delete=False).exists()
    end_time = time.time()

    print(f"Time taken for 1000 exists() checks: {end_time - start_time:.4f} seconds")

if __name__ == '__main__':
    test_queries()
