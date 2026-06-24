from rest_framework import serializers
from organization_unit.models import CostCenter
from organization_unit.models.branch import Branch

class CostCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CostCenter
        fields = '__all__'
class CostCenterCreateSerializer(serializers.Serializer):
    cost_center_code = serializers.CharField(max_length=50)
    cost_center_name = serializers.CharField(max_length=100)
    branch = serializers.PrimaryKeyRelatedField(queryset=Branch.objects.all())
    manager = serializers.CharField(max_length=100)
    responsible_unit = serializers.CharField(max_length=50)

class CostCenterOutputSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    cost_center_code = serializers.CharField()
    cost_center_name = serializers.CharField()
    updated_at = serializers.DateTimeField()