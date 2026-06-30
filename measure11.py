import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def measure_n1_views():
    print("Just to be sure, testing N+1 view optimization strategy")
    # Actually wait, we already added an index to goods.models.ListModel, which makes the 1000 queries run in 0.6s
    # In views, they do:
    # supplier.objects.filter(...).exists()
    # goods_unit.objects.filter(...).exists()
    # etc...
    # There are 8 models queried in goods/views.py create/update/partial_update.
    # It would be great to add compound indexes to ALL of them:
    # openid, supplier_name
    # openid, goods_unit
    # openid, goods_class
    # openid, goods_brand
    # openid, goods_color
    # openid, goods_shape
    # openid, goods_specs
    # openid, goods_origin
