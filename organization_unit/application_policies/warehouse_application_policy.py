# warehouse_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class WarehouseApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create warehouse.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create warehouse.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update warehouse.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update warehouse.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete warehouse.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete warehouse.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view warehouse.")
        return True