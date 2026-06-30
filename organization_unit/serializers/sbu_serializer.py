from rest_framework import serializers
from organization_unit.models import SBU

class SBUCreateSerializer(serializers.Serializer):
    sbu_code = serializers.CharField(max_length=50)
    sbu_name = serializers.CharField(max_length=100)
    sbu_type = serializers.CharField(max_length=50)
    manager = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    product_line_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    service_line_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    remarks = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return SBU.objects.create(**validated_data)


class SBUOutputSerializer(serializers.ModelSerializer):
    # Remove any reference to 'legal_entity' – it does not exist in the SBU model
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
            'remarks',
            'is_active',
            'is_effective_from',
            'is_effective_to',
            'created_at',
            'updated_at'
        ]


class SBUUpdateSerializer(serializers.Serializer):
    sbu_name = serializers.CharField(max_length=100, required=False)
    sbu_type = serializers.CharField(max_length=50, required=False)
    manager = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    product_line_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    service_line_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    remarks = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance