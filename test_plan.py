import os
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

from django.db import connection
from goods.models import ListModel as GoodsModel

def test():
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index' AND tbl_name='goods'")
    print("Indexes on goods table before:", cursor.fetchall())

    # Check current meta
    print("Meta indexes:", getattr(GoodsModel._meta, 'indexes', []))
