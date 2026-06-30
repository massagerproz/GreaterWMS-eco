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
        self.physical_inventory = ''
        self.difference = ''

class BadSerializer(serializers.Serializer):
    creater = serializers.CharField()
    physical_inventory = serializers.SerializerMethodField()
    difference = serializers.SerializerMethodField()

    def get_physical_inventory(self, obj):
        return ''

    def get_difference(self, obj):
        return ''

class ReadOnlyFieldSerializer(serializers.Serializer):
    creater = serializers.CharField()
    physical_inventory = serializers.ReadOnlyField(default='')
    difference = serializers.ReadOnlyField(default='')

def test_serializers():
    print("Testing SerializerMethodField vs ReadOnlyField(default)...")

    instances = [DummyModel() for _ in range(10000)]

    start = time.time()
    for instance in instances:
        _ = BadSerializer(instance).data
    print(f"BadSerializer (MethodField): {time.time() - start:.4f}s")

    start = time.time()
    for instance in instances:
        _ = ReadOnlyFieldSerializer(instance).data
    print(f"ReadOnlyFieldSerializer: {time.time() - start:.4f}s")

if __name__ == '__main__':
    test_serializers()
