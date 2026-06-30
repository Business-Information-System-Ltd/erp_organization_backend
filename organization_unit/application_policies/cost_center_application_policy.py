# from organization_unit.models.cost_center import CostCenter
# from organization_unit.models.base import BaseModel

# class CostCenterApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# cost_center_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class CostCenterApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create cost center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create cost center.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update cost center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update cost center.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete cost center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete cost center.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view cost center.")
        return True