from rest_framework import serializers
from organization_unit.models import Country

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_code', 'country_name', 'country_short_code', 'is_active']
        
class CountryCreateSerializer(serializers.Serializer):
    country_code = serializers.CharField(max_length=3)
    country_name = serializers.CharField(max_length=50)
    country_short_code = serializers.CharField(max_length=3)
    is_active = serializers.BooleanField(default=True)

class CountryOutputSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    country_code = serializers.CharField()
    country_name = serializers.CharField()
    updated_at = serializers.DateTimeField()