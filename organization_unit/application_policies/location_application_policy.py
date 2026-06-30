# location_type_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class LocationApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create location type.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create location type.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update location type.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update location type.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete location type.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete location type.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view location type.")
        return True