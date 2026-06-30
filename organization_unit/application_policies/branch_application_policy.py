# from organization_unit.models.branch import Branch
# from organization_unit.models.base import BaseModel

# class BranchApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# branch_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class BranchApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create branch.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create branch.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update branch.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update branch.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete branch.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete branch.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view branch.")
        return True