import os
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from django.db import connection, reset_queries
from goods.models import ListModel as GoodsModel

def test_query():
    print("Testing goods query...")
    reset_queries()

    start_time = time.time()
    # Simple query matching a pattern in views.py
    qs = GoodsModel.objects.filter(is_delete=False).values('id', 'goods_code', 'goods_supplier', 'goods_class', 'goods_brand')
    list(qs) # Force evaluation
    end_time = time.time()

    print(f"Time taken: {end_time - start_time:.4f} seconds")
    print(f"Number of queries: {len(connection.queries)}")
    if len(connection.queries) > 0:
        print(f"Query: {connection.queries[0]['sql']}")

if __name__ == '__main__':
    test_query()
