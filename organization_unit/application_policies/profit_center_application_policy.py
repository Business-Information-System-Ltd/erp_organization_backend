# from organization_unit.models.profit_center import ProfitCenter
# from organization_unit.models.base import BaseModel

# class ProfitCenterApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# profit_center_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class ProfitCenterApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create profit center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create profit center.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update profit center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update profit center.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete profit center.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete profit center.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view profit center.")
        return True