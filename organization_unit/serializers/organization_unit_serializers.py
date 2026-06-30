# # from rest_framework import serializers

# # from organization_unit.models.organization_unit import OrganizationUnit
# # from organization_unit.constants.constants import OrganizationUnitType
# # class OrganizationUnitCreateSerializer(serializers.ModelSerializer):
# #     parent_unit_id = serializers.PrimaryKeyRelatedField(
# #         queryset=OrganizationUnit.objects.all(),
# #         required=False,
# #         allow_null=True,
# #         write_only=True
# #     )
# #     legal_entity_id = serializers.PrimaryKeyRelatedField(
# #         queryset=OrganizationUnit.objects.all(),
# #         required=False,
# #         allow_null=True,
# #         write_only=True
# #     )
   

# #     class Meta:
# #         model = OrganizationUnit
# #         fields = [
# #             'unit_code', 'unit_name', 'unit_type', 
# #             'parent_unit_id', 'legal_entity_id',
# #             'is_cost_center', 'is_profit_center', 
# #             'is_inventory_storable', 'is_asset_assignable', 
# #             'is_active', 'effective_from', 'effective_to'
# #         ]
     

# #     def create(self, validated_data):
# #         parent_unit = validated_data.pop('parent_unit_id', None)
# #         legal_entity = validated_data.pop('legal_entity_id', None)
# #         # Create the instance with remaining data
# #         instance = OrganizationUnit.objects.create(
# #             parent_unit=parent_unit,
# #             legal_entity=legal_entity,
# #             **validated_data
# #         )
# #         return instance
 
        
        
# # class OrganizationUnitUpdateSerializer(
# #     OrganizationUnitCreateSerializer
# # ):
# #     updated_at = serializers.DateTimeField()


# # class OrganizationUnitQuerySerializer(serializers.Serializer):

# #     q = serializers.CharField(required=False)

# #     unit_code = serializers.CharField(required=False)

# #     unit_name = serializers.CharField(required=False)

# #     unit_type = serializers.CharField(required=False)

# #     is_active = serializers.BooleanField(
# #         required=False,
# #         allow_null=True
# #     )


# # class OrganizationUnitOutputSerializer(serializers.Serializer):

# #     organization_unit_id = serializers.IntegerField()

# #     parent_unit_id = serializers.IntegerField(
# #         allow_null=True
# #     )

# #     legal_entity_id = serializers.IntegerField(
# #         allow_null=True
# #     )

# #     unit_code = serializers.CharField()

# #     unit_name = serializers.CharField()

# #     unit_type = serializers.CharField()

# #     is_active = serializers.BooleanField()

# #     updated_at = serializers.DateTimeField()
# from rest_framework import serializers
# from organization_unit.models import OrganizationUnit

# class OrganizationUnitSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = OrganizationUnit
#         fields = '__all__'

# class OrganizationUnitCreateSerializer(serializers.Serializer):
#     unit_code = serializers.CharField(max_length=50)
#     unit_name = serializers.CharField(max_length=255)
#     unit_type = serializers.CharField(max_length=50)
#     parent_unit = serializers.PrimaryKeyRelatedField(
#         queryset=OrganizationUnit.objects.all(),
#         required=False,
#         allow_null=True
#     )
#     legal_entity = serializers.PrimaryKeyRelatedField(
#         queryset=OrganizationUnit.objects.all(),
#         required=False,
#         allow_null=True
#     )
#     is_cost_center = serializers.BooleanField(default=False)
#     is_profit_center = serializers.BooleanField(default=False)
#     is_inventory_storable = serializers.BooleanField(default=False)
#     is_asset_assignable = serializers.BooleanField(default=False)
#     is_active = serializers.BooleanField(default=True)
#     effective_from = serializers.DateField(required=False, allow_null=True)
#     effective_to = serializers.DateField(required=False, allow_null=True)
#     is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
#     is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

#     def create(self, validated_data):
#         return OrganizationUnit.objects.create(**validated_data)

# class OrganizationUnitOutputSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = OrganizationUnit
#         fields = [
#             'id', 'unit_code', 'unit_name', 'unit_type',
#             'parent_unit', 'legal_entity',
#             'is_cost_center', 'is_profit_center',
#             'is_inventory_storable', 'is_asset_assignable',
#             'is_active', 'effective_from', 'effective_to',
#             'is_effective_from', 'is_effective_to',
#             'created_at', 'updated_at'
#         ]

# class OrganizationUnitUpdateSerializer(serializers.Serializer):
#     unit_name = serializers.CharField(max_length=255, required=False)
#     unit_type = serializers.CharField(max_length=50, required=False)
#     parent_unit = serializers.PrimaryKeyRelatedField(
#         queryset=OrganizationUnit.objects.all(),
#         required=False,
#         allow_null=True
#     )
#     legal_entity = serializers.PrimaryKeyRelatedField(
#         queryset=OrganizationUnit.objects.all(),
#         required=False,
#         allow_null=True
#     )
#     is_cost_center = serializers.BooleanField(required=False)
#     is_profit_center = serializers.BooleanField(required=False)
#     is_inventory_storable = serializers.BooleanField(required=False)
#     is_asset_assignable = serializers.BooleanField(required=False)
#     is_active = serializers.BooleanField(required=False)
#     effective_from = serializers.DateField(required=False, allow_null=True)
#     effective_to = serializers.DateField(required=False, allow_null=True)
#     is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
#     is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

#     def update(self, instance, validated_data):
#         for field, value in validated_data.items():
#             setattr(instance, field, value)
#         instance.save()
#         return instance
from rest_framework import serializers
from organization_unit.models import OrganizationUnit

class OrganizationUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationUnit
        fields = '__all__'

class OrganizationUnitCreateSerializer(serializers.Serializer):
    unit_code = serializers.CharField(max_length=50)
    unit_name = serializers.CharField(max_length=255)
    unit_type = serializers.CharField(max_length=50)
    parent_unit = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )
    is_cost_center = serializers.BooleanField(default=False)
    is_profit_center = serializers.BooleanField(default=False)
    is_inventory_storable = serializers.BooleanField(default=False)
    is_asset_assignable = serializers.BooleanField(default=False)
    is_active = serializers.BooleanField(default=True)
 
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return OrganizationUnit.objects.create(**validated_data)

class OrganizationUnitOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationUnit
        fields = [
            'id', 'unit_code', 'unit_name', 'unit_type',
            'parent_unit', 'legal_entity',
            'is_cost_center', 'is_profit_center',
            'is_inventory_storable', 'is_asset_assignable',
            'is_active', 
            'is_effective_from', 'is_effective_to',
            'created_at', 'updated_at'
        ]

class OrganizationUnitUpdateSerializer(serializers.Serializer):
    unit_name = serializers.CharField(max_length=255, required=False)
    unit_type = serializers.CharField(max_length=50, required=False)
    parent_unit = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )
    is_cost_center = serializers.BooleanField(required=False)
    is_profit_center = serializers.BooleanField(required=False)
    is_inventory_storable = serializers.BooleanField(required=False)
    is_asset_assignable = serializers.BooleanField(required=False)
    is_active = serializers.BooleanField(required=False)
    effective_from = serializers.DateField(required=False, allow_null=True)
    effective_to = serializers.DateField(required=False, allow_null=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

# ✅ ဒီနေရာမှာ ထည့်ပါ
class OrganizationUnitQuerySerializer(serializers.Serializer):
    q = serializers.CharField(required=False, allow_blank=True)
    unit_code = serializers.CharField(required=False, allow_blank=True)
    unit_name = serializers.CharField(required=False, allow_blank=True)
    unit_type = serializers.CharField(required=False, allow_blank=True)
    is_active = serializers.BooleanField(required=False, allow_null=True)
    parent_unit = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=OrganizationUnit.objects.all(),
        required=False,
        allow_null=True
    )