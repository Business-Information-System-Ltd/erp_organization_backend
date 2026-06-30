# from rest_framework import serializers
# from organization_unit.models import Department
# from organization_unit.models.branch import Branch
# from organization_unit.models.cost_center import CostCenter

# class DepartmentCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Department
#         fields = [
#             'dept_code',
#             'dept_name',
#             'branch',
#             'parent_department',
#             'dept_head',
#             'default_cost_center',
#             'default_profit_center',
#         ]
        


# from rest_framework import serializers
# from organization_unit.models import Department
# from organization_unit.models.branch import Branch
# from organization_unit.models.cost_center import CostCenter
# from organization_unit.models.profit_center import ProfitCenter

# class DepartmentCreateSerializer(serializers.Serializer):
#     dept_code = serializers.CharField(max_length=50)
#     dept_name = serializers.CharField(max_length=100)
#     branch = serializers.PrimaryKeyRelatedField(queryset=Branch.objects.all())
#     parent_department = serializers.PrimaryKeyRelatedField(
#         queryset=Department.objects.all(), 
#         required=False, 
#         allow_null=True
#     )
#     dept_head = serializers.CharField(max_length=100)
#     default_cost_center = serializers.PrimaryKeyRelatedField(
#         queryset=CostCenter.objects.all(), 
#         required=False, 
#         allow_null=True
#     )
#     default_profit_center = serializers.PrimaryKeyRelatedField(
#         queryset=ProfitCenter.objects.all(), 
#         required=False, 
#         allow_null=True
#     )

#     def create(self, validated_data):
#         return Department.objects.create(**validated_data)


# class DepartmentOutputSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Department
#         fields = [
#             'id',
#             'dept_code',
#             'dept_name',
#             'branch',
#             'parent_department',
#             'dept_head',
#             'default_cost_center',
#             'default_profit_center',
#             'is_active',
#             'created_at',
#             'updated_at',
#         ]
from rest_framework import serializers
from organization_unit.models import Department
from organization_unit.models.branch import Branch
from organization_unit.models.legal_entity_profile import LegalEntityProfile
from organization_unit.models.cost_center import CostCenter
from organization_unit.models.profit_center import ProfitCenter

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class DepartmentCreateSerializer(serializers.Serializer):
    dept_code = serializers.CharField(max_length=50)
    dept_name = serializers.CharField(max_length=100)
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False,
        allow_null=True
    )
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=True
    )
    parent_department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required=False,
        allow_null=True
    )
    dept_head = serializers.CharField(max_length=100)
    default_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False,
        allow_null=True
    )
    dept_function = serializers.CharField(max_length=50)
    default_profit_center = serializers.PrimaryKeyRelatedField(
        queryset=ProfitCenter.objects.all(),
        required=False,
        allow_null=True
    )
    flags = serializers.CharField(max_length=50)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(default=True)

    def create(self, validated_data):
        return Department.objects.create(**validated_data)

class DepartmentOutputSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)
    legal_entity_name = serializers.CharField(source='legal_entity.legal_entity_name', read_only=True)
    
    class Meta:
        model = Department
        fields = [
            'id', 'dept_code', 'dept_name', 'legal_entity', 'legal_entity_name',
            'branch', 'branch_name', 'parent_department', 'dept_head',
            'default_cost_center', 'dept_function', 'default_profit_center',
            'flags', 'is_effective_from', 'is_effective_to', 'is_active',
            'created_at', 'updated_at'
        ]

class DepartmentUpdateSerializer(serializers.Serializer):
    dept_name = serializers.CharField(max_length=100, required=False)
    legal_entity = serializers.PrimaryKeyRelatedField(
        queryset=LegalEntityProfile.objects.all(),
        required=False,
        allow_null=True
    )
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=False
    )
    parent_department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required=False,
        allow_null=True
    )
    dept_head = serializers.CharField(max_length=100, required=False)
    default_cost_center = serializers.PrimaryKeyRelatedField(
        queryset=CostCenter.objects.all(),
        required=False,
        allow_null=True
    )
    dept_function = serializers.CharField(max_length=50, required=False)
    default_profit_center = serializers.PrimaryKeyRelatedField(
        queryset=ProfitCenter.objects.all(),
        required=False,
        allow_null=True
    )
    flags = serializers.CharField(max_length=50, required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance