from organization_unit.models.country import Country  # Update import path as needed
from organization_unit.models.base import BaseModel

class CountryApplicationPolicy:
    def validate_can_create(self, user):
        pass

    def validate_can_update(self, user):
        pass