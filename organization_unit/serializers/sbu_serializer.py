from rest_framework import serializers
from organization_unit.models import SBU
from organization_unit.constants.constants import SBUType
# organization_unit/serializers/sbu_serializer.py
from rest_framework import serializers
from organization_unit.models import SBU
from organization_unit.constants.constants import SBUType

class SBUCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SBU
        fields = [
            'sbu_code',
            'sbu_name',
            'sbu_type',
            'manager',
            'product_line_code',
            'service_line_code',
            # 'is_active' လိုချင်ရင် ထည့်ပါ (Model မှာမရှိရင် မထည့်ပါနဲ့)
        ]
        # optional: required fields အတွက်
        extra_kwargs = {
            'product_line_code': {'required': False},
            'service_line_code': {'required': False},
        }


        
class SBUCreateSerializer(serializers.Serializer):
    sbu_code = serializers.CharField(max_length=50)
    sbu_name = serializers.CharField(max_length=100)
    sbu_type = serializers.ChoiceField(choices=SBUType.choices)
    manager = serializers.CharField(max_length=100)
    product_line_code = serializers.CharField(max_length=50)
class SBUOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = SBU
        fields = [
            'id',
            'sbu_code',
            'sbu_name',
            'sbu_type',
            'manager',
            'product_line_code',
            'service_line_code',
            'created_at',
            'updated_at',
        ]

class SBUOutputSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    sbu_code = serializers.CharField()
    sbu_name = serializers.CharField()
    manager = serializers.CharField()
    updated_at = serializers.DateTimeField()