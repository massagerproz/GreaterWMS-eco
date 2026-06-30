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
    print("Testing goods partial_update nested queries...")

    # In goods/views.py partial_update:
    # 8 exists() queries check different related models

    start_time = time.time()
    for _ in range(100):
        # Emulate the N+1 pattern in goods/views.py create/update/partial_update
        from supplier.models import ListModel as supplier
        from goodsunit.models import ListModel as goods_unit
        from goodsclass.models import ListModel as goods_class
        from goodsbrand.models import ListModel as goods_brand
        from goodscolor.models import ListModel as goods_color
        from goodsshape.models import ListModel as goods_shape
        from goodsspecs.models import ListModel as goods_specs
        from goodsorigin.models import ListModel as goods_origin

        supplier.objects.filter(openid='test', supplier_name='test', is_delete=False).exists()
        goods_unit.objects.filter(openid='test', goods_unit='test', is_delete=False).exists()
        goods_class.objects.filter(openid='test', goods_class='test', is_delete=False).exists()
        goods_brand.objects.filter(openid='test', goods_brand='test', is_delete=False).exists()
        goods_color.objects.filter(openid='test', goods_color='test', is_delete=False).exists()
        goods_shape.objects.filter(openid='test', goods_shape='test', is_delete=False).exists()
        goods_specs.objects.filter(openid='test', goods_specs='test', is_delete=False).exists()
        goods_origin.objects.filter(openid='test', goods_origin='test', is_delete=False).exists()

    end_time = time.time()
    print(f"Time taken for 800 exists() checks (8 models * 100): {end_time - start_time:.4f} seconds")

if __name__ == '__main__':
    test_queries()
