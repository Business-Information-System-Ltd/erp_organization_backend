# custodian_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class CustodianApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create custodian.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create custodian.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update custodian.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update custodian.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete custodian.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete custodian.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view custodian.")
        return True