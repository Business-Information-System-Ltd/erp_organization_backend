from rest_framework import serializers
from organization_unit.models import StorageLocation
from organization_unit.models.warehouse import Warehouse

class StorageLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StorageLocation
        fields = '__all__'

class StorageLocationCreateSerializer(serializers.Serializer):
    storage_location_code = serializers.CharField(max_length=50)
    storage_location_name = serializers.CharField(max_length=100)
    storage_location_type = serializers.CharField(max_length=20)
    parent_storage_location = serializers.PrimaryKeyRelatedField(
        queryset=StorageLocation.objects.all(),
        required=False,
        allow_null=True
    )
    warehouse = serializers.PrimaryKeyRelatedField(
        queryset=Warehouse.objects.all(),
        required=False,
        allow_null=True
    )
    pickable = serializers.BooleanField(default=False)
    locked = serializers.BooleanField(default=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(default=True)

    def create(self, validated_data):
        return StorageLocation.objects.create(**validated_data)

class StorageLocationOutputSerializer(serializers.ModelSerializer):
    warehouse_name = serializers.CharField(source='warehouse.warehouse_name', read_only=True)
    
    class Meta:
        model = StorageLocation
        fields = [
            'id', 'storage_location_code', 'storage_location_name', 'storage_location_type',
            'parent_storage', 'warehouse', 'warehouse_name',
            'pickable', 'locked',
            'is_effective_from', 'is_effective_to', 'is_active',
            'created_at', 'updated_at'
        ]

class StorageLocationUpdateSerializer(serializers.Serializer):
    storage_name = serializers.CharField(max_length=100, required=False)
    storage_type = serializers.CharField(max_length=20, required=False)
    parent_storage = serializers.PrimaryKeyRelatedField(
        queryset=StorageLocation.objects.all(),
        required=False,
        allow_null=True
    )
    warehouse = serializers.PrimaryKeyRelatedField(
        queryset=Warehouse.objects.all(),
        required=False,
        allow_null=True
    )
    pickable = serializers.BooleanField(required=False)
    locked = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance