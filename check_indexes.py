import os
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

from django.db import connection

def check_indexes():
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index' AND tbl_name='goods'")
    indexes = cursor.fetchall()
    print("Indexes on goods table:")
    for idx in indexes:
        print(f"  {idx[0]}")

if __name__ == '__main__':
    check_indexes()
