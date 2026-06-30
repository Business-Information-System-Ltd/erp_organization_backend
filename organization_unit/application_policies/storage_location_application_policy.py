# storage_location_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class StorageLocationApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create storage location.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create storage location.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update storage location.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update storage location.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete storage location.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete storage location.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view storage location.")
        return True