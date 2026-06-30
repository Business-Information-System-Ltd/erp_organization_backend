# from organization_unit.models.department import Department
# from organization_unit.models.base import BaseModel

# class DepartmentApplicationPolicy:
#     def validate_can_create(self, user):
#         pass

#     def validate_can_update(self, user):
#         pass
# department_application_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class DepartmentApplicationPolicy:
    
    def validate_can_create(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to create department.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot create department.")
        return True
    
    def validate_can_update(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to update department.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot update department.")
        return True
    
    def validate_can_delete(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to delete department.")
        if not user.is_active:
            raise BusinessValidationError("Inactive user cannot delete department.")
        return True
    
    def validate_can_view(self, user):
        if not user:
            raise BusinessValidationError("User is required.")
        if not user.is_authenticated:
            raise BusinessValidationError("User must be authenticated to view department.")
        return True