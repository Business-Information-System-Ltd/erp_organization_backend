# from rest_framework import serializers
# from organization_unit.models import ProfitCenter
# from organization_unit.models.sbu import SBU
# from organization_unit.models.branch import Branch

# class ProfitCenterSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProfitCenter
#         fields = [
#             'profit_center_code',
#             'profit_center_name',
#             'legal_entity',  
#             'sbu',
#             'branch',
#             'manager',
#             'is_active',
#         ]
        
# class ProfitCenterCreateSerializer(serializers.Serializer):
#     profit_center_code = serializers.CharField(max_length=50)
#     profit_center_name = serializers.CharField(max_length=100)
#     sbu = serializers.PrimaryKeyRelatedField(queryset=SBU.objects.all())
#     branch = serializers.PrimaryKeyRelatedField(queryset=Branch.objects.all())
#     manager = serializers.CharField(max_length=100)
# class ProfitCenterOutputSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProfitCenter
#         fields = [
#             'id',
#             'profit_center_code',
#             'profit_center_name',
#             'legal_entity',
#             'sbu',
#             'branch',
#             'manager',
#             'is_active',
#             'created_at',
#             'updated_at',
#         ]
# class ProfitCenterOutputSerializer(serializers.Serializer):
#     id = serializers.UUIDField()
#     profit_center_code = serializers.CharField()
#     profit_center_name = serializers.CharField()
#     updated_at = serializers.DateTimeField()
from rest_framework import serializers
from organization_unit.models import ProfitCenter
from organization_unit.models.sbu import SBU
from organization_unit.models.branch import Branch

class ProfitCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfitCenter
        fields = '__all__'

class ProfitCenterCreateSerializer(serializers.Serializer):
    profit_center_code = serializers.CharField(max_length=50)
    profit_center_name = serializers.CharField(max_length=100)
    sbu = serializers.PrimaryKeyRelatedField(
        queryset=SBU.objects.all(),
        required=True
    )
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=True
    )
    manager = serializers.CharField(max_length=100)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(default=True)

    def create(self, validated_data):
        return ProfitCenter.objects.create(**validated_data)

class ProfitCenterOutputSerializer(serializers.ModelSerializer):
    sbu_name = serializers.CharField(source='sbu.sbu_name', read_only=True)
    branch_name = serializers.CharField(source='branch.branch_name', read_only=True)
    
    class Meta:
        model = ProfitCenter
        fields = [
            'id', 'profit_center_code', 'profit_center_name',
            'sbu', 'sbu_name', 'branch', 'branch_name', 'manager',
            'is_effective_from', 'is_effective_to', 'is_active',
            'created_at', 'updated_at'
        ]

class ProfitCenterUpdateSerializer(serializers.Serializer):
    profit_center_name = serializers.CharField(max_length=100, required=False)
    sbu = serializers.PrimaryKeyRelatedField(
        queryset=SBU.objects.all(),
        required=False
    )
    branch = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(),
        required=False
    )
    manager = serializers.CharField(max_length=100, required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance