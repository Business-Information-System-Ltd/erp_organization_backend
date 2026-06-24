from rest_framework import serializers
from organization_unit.models import Department
from organization_unit.models.branch import Branch
from organization_unit.models.cost_center import CostCenter

class DepartmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            'dept_code',
            'dept_name',
            'branch',
            'parent_department',
            'dept_head',
            'default_cost_center',
            'default_profit_center',
        ]
        


from rest_framework import serializers
from organization_unit.models import Department
from organization_unit.models.branch import Branch
from organization_unit.models.cost_center import CostCenter
from organization_unit.models.profit_center import ProfitCenter

class DepartmentCreateSerializer(serializers.Serializer):
    dept_code = serializers.CharField(max_length=50)
    dept_name = serializers.CharField(max_length=100)
    branch = serializers.PrimaryKeyRelatedField(queryset=Branch.objects.all())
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
    default_profit_center = serializers.PrimaryKeyRelatedField(
        queryset=ProfitCenter.objects.all(), 
        required=False, 
        allow_null=True
    )

    def create(self, validated_data):
        return Department.objects.create(**validated_data)


class DepartmentOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            'id',
            'dept_code',
            'dept_name',
            'branch',
            'parent_department',
            'dept_head',
            'default_cost_center',
            'default_profit_center',
            'is_active',
            'created_at',
            'updated_at',
        ]