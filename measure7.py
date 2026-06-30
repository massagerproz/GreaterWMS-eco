import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from rest_framework import serializers

class DummyModel:
    def __init__(self):
        self.creater = 'test'
        self.create_time = '2023-01-01 10:00:00'
        self.update_time = '2023-01-01 10:00:00'

class BadSerializer(serializers.Serializer):
    creater = serializers.CharField()
    physical_inventory = serializers.SerializerMethodField()
    difference = serializers.SerializerMethodField()

    def get_physical_inventory(self, obj):
        return ''

    def get_difference(self, obj):
        return ''

class GoodSerializer(serializers.Serializer):
    creater = serializers.CharField()
    physical_inventory = serializers.CharField(default='')
    difference = serializers.CharField(default='')

def test_serializers():
    print("Testing SerializerMethodField vs CharField(default)...")

    instances = [DummyModel() for _ in range(10000)]

    start = time.time()
    for instance in instances:
        _ = BadSerializer(instance).data
    print(f"BadSerializer (MethodField): {time.time() - start:.4f}s")

    start = time.time()
    for instance in instances:
        _ = GoodSerializer(instance).data
    print(f"GoodSerializer (CharField defaults): {time.time() - start:.4f}s")

if __name__ == '__main__':
    test_serializers()
