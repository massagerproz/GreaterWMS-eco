import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from cyclecount.models import CyclecountModeDayModel
from cyclecount.serializers import FileRenderSerializer
from rest_framework import serializers

class FastFileRenderSerializer(serializers.ModelSerializer):
    creater = serializers.CharField(read_only=False, required=False)
    physical_inventory = serializers.CharField(default='', read_only=True)
    difference = serializers.CharField(default='', read_only=True)
    create_time = serializers.DateTimeField(read_only=True, format='%Y-%m-%d %H:%M:%S')
    update_time = serializers.DateTimeField(read_only=True, format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = CyclecountModeDayModel
        ref_name = 'FastCyclecountFileRenderSerializer'
        exclude = ['openid']

def test_serializers():
    print("Testing full serializer instantiation + data access...")

    # create some data
    for i in range(100):
        CyclecountModeDayModel.objects.create(
            openid='test_openid',
            creater=f'test_creater_{i}',
        )

    instances = list(CyclecountModeDayModel.objects.all())

    start = time.time()
    for _ in range(10): # 1000 items total
        data = (FileRenderSerializer(instance).data for instance in instances)
        list(data)
    print(f"FileRenderSerializer (MethodField): {time.time() - start:.4f}s")

    start = time.time()
    for _ in range(10):
        data = (FastFileRenderSerializer(instance).data for instance in instances)
        list(data)
    print(f"FastFileRenderSerializer (CharField default): {time.time() - start:.4f}s")

if __name__ == '__main__':
    test_serializers()
