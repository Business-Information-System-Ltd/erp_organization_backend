from rest_framework import serializers
from organization_unit.models import CostCenter
from organization_unit.models.branch import Branch
from organization_unit.models.legal_entity_profile import LegalEntityProfile

class CostCenterCreateSerializer(serializers.Serializer):
    cost_center_code = serializers.CharField(max_length=50)
    cost_center_name = serializers.CharField(max_length=100)
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=False,
        allow_null=True
    )
    parent_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False,
        allow_null=True
    )
    manager = serializers.CharField(max_length=100)
    responsible_unit = serializers.CharField(max_length=50)
    responsible_unit_type = serializers.CharField(
        max_length=100,
        required=False,
        allow_blank=True,
        allow_null=True
    )
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return CostCenter.objects.create(**validated_data)


class CostCenterOutputSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    parent_cost_center_name = serializers.CharField(
        source='parent_cost_center.cost_center_name',
        read_only=True
    )

    class Meta:
        model = CostCenter
        fields = [
            'id',
            'cost_center_code',
            'cost_center_name',
            'branch',
            'branch_name',
            'parent_cost_center',
            'parent_cost_center_name',
            'legal_entity',
            'legal_entity_name',
            'manager',
            'responsible_unit',
            'responsible_unit_type',
            'is_active',
            'is_effective_from',
            'is_effective_to',
            'created_at',
            'updated_at'
        ]


class CostCenterUpdateSerializer(serializers.Serializer):
    cost_center_name = serializers.CharField(max_length=100, required=False)
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=False,
        allow_null=True
    )
    parent_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False,
        allow_null=True
    )
    manager = serializers.CharField(max_length=100, required=False)
    responsible_unit = serializers.CharField(max_length=50, required=False)
    responsible_unit_type = serializers.CharField(
        max_length=100,
        required=False,
        allow_blank=True,
        allow_null=True
    )
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance