# from rest_framework import serializers
# from organization_unit.models import Country

# class CountrySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Country
#         fields = ['id', 'country_code', 'country_name', 'country_short_code', 'is_active']
        
# class CountryCreateSerializer(serializers.Serializer):
#     country_code = serializers.CharField(max_length=3)
#     country_name = serializers.CharField(max_length=50)
#     country_short_code = serializers.CharField(max_length=3)
#     is_active = serializers.BooleanField(default=True)

# class CountryOutputSerializer(serializers.Serializer):
#     id = serializers.UUIDField()
#     country_code = serializers.CharField()
#     country_name = serializers.CharField()

#     updated_at = serializers.DateTimeField()
from rest_framework import serializers
from organization_unit.models import Country

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class CountryCreateSerializer(serializers.Serializer):
    country_code = serializers.CharField(max_length=3)
    country_name = serializers.CharField(max_length=50)
    country_short_code = serializers.CharField(max_length=3, required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        return Country.objects.create(**validated_data)

class CountryOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = [
            'id', 'country_code', 'country_name', 'country_short_code',
            'is_active', 'is_effective_from', 'is_effective_to',
            'created_at', 'updated_at'
        ]

class CountryUpdateSerializer(serializers.Serializer):
    country_name = serializers.CharField(max_length=50, required=False)
    country_short_code = serializers.CharField(max_length=3, required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance