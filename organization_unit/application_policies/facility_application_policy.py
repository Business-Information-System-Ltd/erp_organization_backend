# facility_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class FacilityApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create facility.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create facility.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update facility.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update facility.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete facility.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete facility.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view facility.")
        return True