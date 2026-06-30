import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test_queries():
    print("Testing select_related/prefetch_related...")

    # We already added an index, let's test if we can do better by looking up the related data in one go?
    pass
