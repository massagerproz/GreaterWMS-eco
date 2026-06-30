import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test_queries():
    print("Testing exists() pattern with individual indexes vs compound indexes...")
    pass
