from rest_framework import serializers

from organization_unit.models.organization_unit import OrganizationUnit
from organization_unit.constants.constants import OrganizationUnitType
class OrganizationUnitCreateSerializer(serializers.ModelSerializer):
    parent_unit_id = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True,
        write_only=True
    )
    legal_entity_id = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True,
        write_only=True
    )
   

    class Meta:
        model = OrganizationUnit
        fields = [
            'unit_code', 'unit_name', 'unit_type', 
            'parent_unit_id', 'legal_entity_id',
            'is_cost_center', 'is_profit_center', 
            'is_inventory_storable', 'is_asset_assignable', 
            'is_active', 'effective_from', 'effective_to'
        ]
     

    def create(self, validated_data):
        parent_unit = validated_data.pop('parent_unit_id', None)
        legal_entity = validated_data.pop('legal_entity_id', None)
        # Create the instance with remaining data
        instance = OrganizationUnit.objects.create(
            parent_unit=parent_unit,
            legal_entity=legal_entity,
            **validated_data
        )
        return instance
 
        
        
class OrganizationUnitUpdateSerializer(
    OrganizationUnitCreateSerializer
):
    updated_at = serializers.DateTimeField()


class OrganizationUnitQuerySerializer(serializers.Serializer):

    q = serializers.CharField(required=False)

    unit_code = serializers.CharField(required=False)

    unit_name = serializers.CharField(required=False)

    unit_type = serializers.CharField(required=False)

    is_active = serializers.BooleanField(
        required=False,
        allow_null=True
    )


class OrganizationUnitOutputSerializer(serializers.Serializer):

    organization_unit_id = serializers.IntegerField()

    parent_unit_id = serializers.IntegerField(
        allow_null=True
    )

    legal_entity_id = serializers.IntegerField(
        allow_null=True
    )

    unit_code = serializers.CharField()

    unit_name = serializers.CharField()

    unit_type = serializers.CharField()

    is_active = serializers.BooleanField()

    updated_at = serializers.DateTimeField()