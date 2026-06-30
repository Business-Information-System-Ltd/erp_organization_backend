from rest_framework import serializers
from organization_unit.models import Location

class LocationCreateSerializer(serializers.Serializer):
    # ----- All writable fields (required where applicable) -----
    location_type_code = serializers.CharField(max_length=50)
    location_type_name = serializers.CharField(max_length=100)
    location_type = serializers.CharField(max_length=50)          # maps to 'category'
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(default=True)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    # Boolean flags
    requires_legal_entity = serializers.BooleanField(default=False)
    requires_responsible_branch = serializers.BooleanField(default=False)
    requires_department = serializers.BooleanField(default=False)
    requires_custodian = serializers.BooleanField(default=False)
    requires_address = serializers.BooleanField(default=False)
    requires_gps = serializers.BooleanField(default=False)
    external_location_allowed = serializers.BooleanField(default=False)
    default_internal_location = serializers.BooleanField(default=False)

    default_asset = serializers.BooleanField(default=False)
    default_inventory = serializers.BooleanField(default=False)
    default_critical = serializers.BooleanField(default=False)

    show_atm_fields = serializers.BooleanField(default=False)
    show_data_center_dr_fields = serializers.BooleanField(default=False)
    show_vault_cash_location_fields = serializers.BooleanField(default=False)
    show_project_site_fields = serializers.BooleanField(default=False)

    validation_severity = serializers.ChoiceField(
        choices=Location.ValidationSeverity.choices,
        default=Location.ValidationSeverity.ERROR
    )

    def create(self, validated_data):
        if 'location_type' in validated_data:
            validated_data['category'] = validated_data.pop('location_type')
        return Location.objects.create(**validated_data)


class LocationOutputSerializer(serializers.ModelSerializer):
    location_type = serializers.CharField(source='category', read_only=True)

    class Meta:
        model = Location
        fields = '__all__'   # Quickest way to include everything


class LocationUpdateSerializer(serializers.Serializer):
    # ----- All fields are optional for updates -----
    location_type_code = serializers.CharField(max_length=50, required=False)
    location_type_name = serializers.CharField(max_length=100, required=False)
    location_type = serializers.CharField(max_length=50, required=False)
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    is_active = serializers.BooleanField(required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)

    requires_legal_entity = serializers.BooleanField(required=False)
    requires_responsible_branch = serializers.BooleanField(required=False)
    requires_department = serializers.BooleanField(required=False)
    requires_custodian = serializers.BooleanField(required=False)
    requires_address = serializers.BooleanField(required=False)
    requires_gps = serializers.BooleanField(required=False)
    external_location_allowed = serializers.BooleanField(required=False)
    default_internal_location = serializers.BooleanField(required=False)

    default_asset = serializers.BooleanField(required=False)
    default_inventory = serializers.BooleanField(required=False)
    default_critical = serializers.BooleanField(required=False)

    show_atm_fields = serializers.BooleanField(required=False)
    show_data_center_dr_fields = serializers.BooleanField(required=False)
    show_vault_cash_location_fields = serializers.BooleanField(required=False)
    show_project_site_fields = serializers.BooleanField(required=False)

    validation_severity = serializers.ChoiceField(
        choices=Location.ValidationSeverity.choices,
        required=False
    )

    def update(self, instance, validated_data):
        if 'location_type' in validated_data:
            validated_data['category'] = validated_data.pop('location_type')
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance