from rest_framework import serializers
from organization_unit.models import Custodian
from organization_unit.models.branch import Branch
from organization_unit.models.legal_entity_profile import LegalEntityProfile
from organization_unit.models.department import Department

class CustodianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Custodian
        fields = '__all__'

class CustodianCreateSerializer(serializers.Serializer):
    custodian_id = serializers.CharField(max_length=50)
    custodian_name = serializers.CharField(max_length=100)
    custodian_type = serializers.CharField(max_length=50)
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
    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required=False,
        allow_null=True
    )
    email = serializers.EmailField(required=False, allow_blank=True, allow_null=True)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return Custodian.objects.create(**validated_data)

class CustodianOutputSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    department_name = serializers.CharField(source='department.dept_name', read_only=True)
    
    class Meta:
        model = Custodian
        fields = [
            'id', 'custodian_id', 'custodian_name', 'custodian_type',
            'branch', 'branch_name', 'legal_entity', 'legal_entity_name',
            'department', 'department_name', 'email', 'phone', 'address',
            'is_active', 'is_effective_from', 'is_effective_to',
            'created_at', 'updated_at'
        ]

class CustodianUpdateSerializer(serializers.Serializer):
    custodian_name = serializers.CharField(max_length=100, required=False)
    custodian_type = serializers.CharField(max_length=50, required=False)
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
    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required=False,
        allow_null=True
    )
    email = serializers.EmailField(required=False, allow_blank=True, allow_null=True)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance