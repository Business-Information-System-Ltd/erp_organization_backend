from rest_framework import serializers
from organization_unit.models import Warehouse
from organization_unit.models.branch import Branch
from organization_unit.models.legal_entity_profile import LegalEntityProfile
from organization_unit.models.location import Location

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = '__all__'

class WarehouseCreateSerializer(serializers.Serializer):
    warehouse_code = serializers.CharField(max_length=50)
    warehouse_name = serializers.CharField(max_length=100)
    warehouse_type = serializers.CharField(max_length=50)
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=True
    )
    location = serializers.PrimaryKeyRelatedField(
        queryset=Location.objects.all(),
        required=False,
        allow_null=True
    )
    manager = serializers.CharField(max_length=100)
    capacity = serializers.DecimalField(max_digits=10, decimal_places=2)
    is_active = serializers.BooleanField(default=True)
    address = serializers.CharField(max_length=255)
    city = serializers.CharField(max_length=100)
    country = serializers.CharField(max_length=100)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True, allow_null=True)
    email = serializers.EmailField(required=False, allow_blank=True, allow_null=True)
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return Warehouse.objects.create(**validated_data)

class WarehouseOutputSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)  # ✅ ဒီမှာ ပြင်ထားတယ်
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    location_name = serializers.CharField(source='location.location_name', read_only=True, default=None)
    
    class Meta:
        model = Warehouse
        fields = [
            'id', 'warehouse_code', 'warehouse_name', 'warehouse_type',
            'branch', 'branch_name', 'legal_entity', 'legal_entity_name',
            'location', 'location_name', 'manager', 'capacity',
            'is_active', 'address', 'city', 'country',
            'phone', 'email', 'description',
            'is_effective_from', 'is_effective_to',
            'created_at', 'updated_at'
        ]

class WarehouseUpdateSerializer(serializers.Serializer):
    warehouse_name = serializers.CharField(max_length=100, required=False)
    warehouse_type = serializers.CharField(max_length=50, required=False)
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False,
        allow_null=True
    )
    location = serializers.PrimaryKeyRelatedField(
        queryset=Location.objects.all(),
        required=False,
        allow_null=True
    )
    manager = serializers.CharField(max_length=100, required=False)
    capacity = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    is_active = serializers.BooleanField(required=False)
    address = serializers.CharField(max_length=255, required=False)
    city = serializers.CharField(max_length=100, required=False)
    country = serializers.CharField(max_length=100, required=False)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True, allow_null=True)
    email = serializers.EmailField(required=False, allow_blank=True, allow_null=True)
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance