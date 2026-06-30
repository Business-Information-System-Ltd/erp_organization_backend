# from rest_framework import serializers
# from organization_unit.models.organization_unit import OrganizationUnit
# from organization_unit.models import LegalEntityProfile
# from organization_unit.validators.legal_entity_validators import (
#     validate_organization_code,
#     validate_registration_no,
#     validate_tax_registration_no
# )
# from organization_unit.constants.constants import LegalFormType


# class LegalEntityCreateSerializer(serializers.Serializer):
#     organization = serializers.PrimaryKeyRelatedField(
#         queryset=OrganizationUnit.objects.filter(unit_type="LEGAL_ENTITY")
#     )
#     legal_entity_code = serializers.CharField(validators=[validate_organization_code])
#     legal_entity_name = serializers.CharField()

#     trading_name = serializers.CharField(required=False, allow_blank=True)

#     registration_number = serializers.CharField(validators=[validate_registration_no])
#     tax_registration_number = serializers.CharField(validators=[validate_tax_registration_no])

#     country_code = serializers.CharField(required=False, allow_blank=True)
#     presentation_currency = serializers.CharField()
#     financial_year_start = serializers.CharField(max_length=50)
#     default_timezone = serializers.CharField(max_length=100, required=False,allow_blank=True)

#     city = serializers.CharField(max_length=50, required=False,allow_blank=True)
#     address = serializers.CharField(required=False,allow_blank=True)

#     legal_form = serializers.ChoiceField(
#         choices=LegalFormType.choices
#     )
# from rest_framework import serializers

# class LegalEntityCreateSerializer(serializers.ModelSerializer):
   
#     legal_form = serializers.ChoiceField(
#         choices=LegalFormType.choices,
#         required=True
#     )

#     class Meta:
#         model = LegalEntityProfile
#         fields = [
#             'legal_entity_code',
#             'legal_entity_name',
#             'trading_name',
#             'registration_number',
#             'tax_registration_number',
#             'country_code',
#             'functional_currency',
#             'financial_year_start',
#             'default_timezone',
#             'city',
#             'address',
#             'legal_form',
#             'presentation_currency',
#         ]


# class LegalEntityOutputSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     organization = serializers.PrimaryKeyRelatedField(read_only=True)
#     legal_entity_code = serializers.CharField()
#     legal_entity_name = serializers.CharField()
#     registration_number = serializers.CharField()
#     tax_registration_number = serializers.CharField()
#     updated_at = serializers.DateTimeField()
from rest_framework import serializers
from organization_unit.models import LegalEntityProfile

class LegalEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = LegalEntityProfile
        fields = '__all__'

class LegalEntityCreateSerializer(serializers.Serializer):
    legal_entity_code = serializers.CharField(max_length=50)
    legal_entity_name = serializers.CharField(max_length=255)
    trading_name = serializers.CharField(max_length=255, required=False, allow_blank=True, allow_null=True)
    registration_number = serializers.CharField(max_length=100)
    tax_registration_number = serializers.CharField(max_length=100)
    country_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    functional_currency = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    financial_year_start = serializers.CharField(max_length=50)
    default_timezone = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    city = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    legal_form = serializers.CharField(max_length=100)
    presentation_currency = serializers.CharField(max_length=3)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(default=True)

    def create(self, validated_data):
        return LegalEntityProfile.objects.create(**validated_data)

class LegalEntityOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = LegalEntityProfile
        fields = [
            'id', 'legal_entity_code', 'legal_entity_name', 'trading_name',
            'registration_number', 'tax_registration_number', 'country_code',
            'functional_currency', 'financial_year_start', 'default_timezone',
            'city', 'address', 'legal_form', 'presentation_currency',
            'is_effective_from', 'is_effective_to', 'is_active',
            'created_at', 'updated_at'
        ]

class LegalEntityUpdateSerializer(serializers.Serializer):
    legal_entity_name = serializers.CharField(max_length=255, required=False)
    trading_name = serializers.CharField(max_length=255, required=False, allow_blank=True, allow_null=True)
    registration_number = serializers.CharField(max_length=100, required=False)
    tax_registration_number = serializers.CharField(max_length=100, required=False)
    country_code = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    functional_currency = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    financial_year_start = serializers.CharField(max_length=50, required=False)
    default_timezone = serializers.CharField(max_length=100, required=False, allow_blank=True, allow_null=True)
    city = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    address = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    legal_form = serializers.CharField(max_length=100, required=False)
    presentation_currency = serializers.CharField(max_length=3, required=False)
    is_effective_from = serializers.DateTimeField(required=False, allow_null=True)
    is_effective_to = serializers.DateTimeField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance