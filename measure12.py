import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "greaterwms.settings")
import django
django.setup()

import time
from stock.models import StockBinModel
from stock.serializers import StockBinGetSerializer
from rest_framework import serializers
from django.utils import timezone

class FastStockBinGetSerializer(serializers.ModelSerializer):
    bin_name = serializers.CharField(read_only=True, required=False)
    goods_code = serializers.CharField(read_only=True, required=False)
    goods_desc = serializers.CharField(read_only=True, required=False)
    goods_qty = serializers.IntegerField(read_only=True, required=False)
    pick_qty = serializers.IntegerField(read_only=True, required=False)
    picked_qty = serializers.IntegerField(read_only=True, required=False)
    bin_size = serializers.CharField(read_only=True, required=False)
    bin_property = serializers.CharField(read_only=True, required=False)
    qty = serializers.IntegerField(read_only=True, default=0)
    t_code = serializers.CharField(read_only=True, required=False)
    create_time = serializers.DateTimeField(read_only=True, format='%Y-%m-%d %H:%M:%S')
    update_time = serializers.DateTimeField(read_only=True, format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = StockBinModel
        exclude = ['openid', ]
        read_only_fields = ['id', 'create_time', 'update_time', ]


def test_serializers():
    print("Testing stock full serializer instantiation + data access...")

    # create some data
    for i in range(100):
        StockBinModel.objects.create(
            openid='test_openid',
            bin_name=f'test_bin_{i}',
            create_time=timezone.now(),
            update_time=timezone.now(),
        )

    instances = list(StockBinModel.objects.all())

    start = time.time()
    for _ in range(10): # 1000 items total
        data = (StockBinGetSerializer(instance).data for instance in instances)
        list(data)
    print(f"StockBinGetSerializer (MethodField): {time.time() - start:.4f}s")

    start = time.time()
    for _ in range(10):
        data = (FastStockBinGetSerializer(instance).data for instance in instances)
        list(data)
    print(f"FastStockBinGetSerializer (IntegerField default): {time.time() - start:.4f}s")

if __name__ == '__main__':
    test_serializers()
