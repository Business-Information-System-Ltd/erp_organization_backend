# from django.db import models
# from organization_unit.models.organization_unit import OrganizationUnit
# from organization_unit.models.base import BaseModel
# from organization_unit.constants.constants import LegalFormType


# class LegalEntityProfile(BaseModel):
#     organization = models.OneToOneField(
#     'organization_unit.OrganizationUnit',
#     null=True,
#     blank=True,
#     on_delete=models.CASCADE, related_name='legal_entity_profile',
# )

#     legal_entity_code = models.CharField(max_length=50, unique=True)
#     legal_entity_name = models.CharField(max_length=255)

#     trading_name = models.CharField(max_length=255, blank=True)
#     registration_number = models.CharField(max_length=100)
#     tax_registration_number = models.CharField(max_length=100)

#     country_code = models.CharField(max_length=50, blank=True)
#     functional_currency = models.CharField(max_length=50, blank=True)

#     financial_year_start = models.CharField(max_length=50)
#     default_timezone = models.CharField(max_length=100, blank=True)

#     city = models.CharField(max_length=50, blank=True)
#     address = models.TextField(blank=True)

#     legal_form = models.CharField(
#         max_length=100,
#         choices=LegalFormType.choices
#     )

#     presentation_currency = models.CharField(max_length=3)

#      effective_from = models.DateField(
#         null=True,
#         blank=True
#     )
#     effective_to = models.DateField(
#         null=True,
#         blank=True
#     )
#     class Meta:
#         db_table = "org_legal_entity_profiles"

#     def __str__(self):
#         return self.legal_entity_name
from django.db import models
from organization_unit.models.base import BaseModel
from organization_unit.constants.constants import LegalFormType


class LegalEntityProfile(BaseModel):
    organization = models.OneToOneField(
        'organization_unit.OrganizationUnit',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='legal_entity_profile',
    )

    legal_entity_code = models.CharField(max_length=50, unique=True)
    legal_entity_name = models.CharField(max_length=255)

    trading_name = models.CharField(max_length=255, blank=True)
    registration_number = models.CharField(max_length=100)
    tax_registration_number = models.CharField(max_length=100)

    country_code = models.CharField(max_length=50, blank=True)
    functional_currency = models.CharField(max_length=50, blank=True)

    financial_year_start = models.CharField(max_length=50)
    default_timezone = models.CharField(max_length=100, blank=True)

    city = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)

    legal_form = models.CharField(
        max_length=100,
        choices=LegalFormType.choices
    )

    presentation_currency = models.CharField(max_length=3)
    
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'org_legal_entity_profiles'

    def __str__(self):
        return self.legal_entity_name