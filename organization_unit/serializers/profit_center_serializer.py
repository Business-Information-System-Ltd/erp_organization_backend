from rest_framework import serializers
from organization_unit.models import ProfitCenter
from organization_unit.models.sbu import SBU
from organization_unit.models.branch import Branch

class ProfitCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfitCenter
        fields = [
            'profit_center_code',
            'profit_center_name',
            'legal_entity',  
            'sbu',
            'branch',
            'manager',
            'is_active',
        ]
        
class ProfitCenterCreateSerializer(serializers.Serializer):
    profit_center_code = serializers.CharField(max_length=50)
    profit_center_name = serializers.CharField(max_length=100)
    sbu = serializers.PrimaryKeyRelatedField(queryset=SBU.objects.all())
    branch = serializers.PrimaryKeyRelatedField(queryset=Branch.objects.all())
    manager = serializers.CharField(max_length=100)
class ProfitCenterOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfitCenter
        fields = [
            'id',
            'profit_center_code',
            'profit_center_name',
            'legal_entity',
            'sbu',
            'branch',
            'manager',
            'is_active',
            'created_at',
            'updated_at',
        ]
class ProfitCenterOutputSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    profit_center_code = serializers.CharField()
    profit_center_name = serializers.CharField()
    updated_at = serializers.DateTimeField()