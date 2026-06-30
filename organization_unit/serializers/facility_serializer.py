from rest_framework import serializers
from organization_unit.models import Facility
from organization_unit.models.branch import Branch
from organization_unit.models.legal_entity_profile import LegalEntityProfile

class FacilityCreateSerializer(serializers.Serializer):
    facility_code = serializers.CharField(max_length=50)
    facility_name = serializers.CharField(max_length=100)
    facility_type = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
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
    is_inventory = serializers.BooleanField(default=False)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return Facility.objects.create(**validated_data)


class FacilityOutputSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)

    class Meta:
        model = Facility
        fields = [
            'id', 'facility_code', 'facility_name', 'facility_type',
            'branch', 'branch_name', 'legal_entity', 'legal_entity_name',
            'is_inventory', 'is_active', 'is_effective_from', 'is_effective_to',
            'created_at', 'updated_at'
        ]


class FacilityUpdateSerializer(serializers.Serializer):
    facility_name = serializers.CharField(max_length=100, required=False)
    facility_type = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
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
    is_inventory = serializers.BooleanField(required=False)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance