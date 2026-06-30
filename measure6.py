import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from goods.models import ListModel as GoodsModel

def test_n1_query():
    # Emulate the loop logic in cyclecount/views.py FileDownloadView
    print("Testing N+1 vs select_related/prefetch_related...")
    start = time.time()
    pass

if __name__ == '__main__':
    test_n1_query()
