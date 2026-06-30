# from organization_unit.models.country import Country  # Update import path as needed
# from organization_unit.models.base import BaseModel

# class CountryApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# country_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class CountryApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create country.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create country.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update country.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update country.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete country.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete country.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view country.")
        return True