from rest_framework import serializers
from organization_unit.models import Branch
from organization_unit.models.country import Country
from organization_unit.models.legal_entity_profile import LegalEntityProfile
from organization_unit.models.cost_center import CostCenter
from organization_unit.models.profit_center import ProfitCenter

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'

class BranchCreateSerializer(serializers.Serializer):
    branch_code = serializers.CharField(max_length=50)
    branch_name = serializers.CharField(max_length=100)
    country = serializers.PrimaryKeyRelatedField(queryset=Country.objects.all())
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False, allow_null=True
    )
    region = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    zone = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    branch_manager = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    city = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    default_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False, allow_null=True
    )
    default_profit_center = serializers.PrimaryKeyRelatedField(
        queryset=ProfitCenter.objects.all(),
        required=False, allow_null=True
    )

    def create(self, validated_data):
        return Branch.objects.create(**validated_data)

class BranchOutputSerializer(serializers.ModelSerializer):
    country_name = serializers.CharField(source='country.country_name', read_only=True)
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    
    class Meta:
        model = Branch
        fields = [
            'id', 'branch_code', 'branch_name', 'country', 'country_name',
            'legal_entity', 'legal_entity_name', 'region', 'zone',
            'branch_manager', 'city', 'address', 'is_active',
            'is_effective_from', 'is_effective_to',
            'default_cost_center', 'default_profit_center',
            'departments', 'cost_centers', 'physical_locations', 'ATM_Locations',
            'created_at', 'updated_at'
        ]

class BranchUpdateSerializer(serializers.Serializer):
    branch_name = serializers.CharField(max_length=100, required=False)
    country = serializers.PrimaryKeyRelatedField(queryset=Country.objects.all(), required=False)
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False, allow_null=True
    )
    region = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    zone = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    branch_manager = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    city = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    default_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False, allow_null=True
    )
    default_profit_center = serializers.PrimaryKeyRelatedField(
        queryset=ProfitCenter.objects.all(),
        required=False, allow_null=True
    )

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance