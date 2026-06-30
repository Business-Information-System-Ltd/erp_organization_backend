# from organization_unit.models.sbu import SBU
# from organization_unit.models.base import BaseModel

# class SBUApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# sbu_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class SBUApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create SBU.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create SBU.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update SBU.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update SBU.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete SBU.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete SBU.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view SBU.")
        return True