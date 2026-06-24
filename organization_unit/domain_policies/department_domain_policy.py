# from organization_unit.common.exceptions.exceptions import (
#     BusinessValidationError
# )
# import re 
# class DepartmentDomainPolicy:
#     def validate_hierarchy(self, unit, parent):
     
#         current = parent
#         while current:
#             if current.id == unit.id:
#                 raise BusinessValidationError("Circular hierarchy detected.")
#             current = current.parent_department
from organization_unit.common.exceptions.exceptions import BusinessValidationError

class DepartmentDomainPolicy:
    def validate_create(self, data):
        """
        Validate department creation data.
        Only check fields that exist in Department model.
        """
        # Required fields စစ်ဆေးမှု
        if not data.get('dept_code'):
            raise BusinessValidationError("Department code is required")
        if not data.get('dept_name'):
            raise BusinessValidationError("Department name is required")
        if not data.get('branch'):
            raise BusinessValidationError("Branch is required")
        
        # Optional: dept_code အနည်းဆုံး 3 လုံးရှိရမယ်
        if data.get('dept_code') and len(data['dept_code']) < 3:
            raise BusinessValidationError("Department code must be at least 3 characters")

    def validate_update(self, instance, data):
        """
        Validate department update data.
        """
        if 'dept_code' in data and not data['dept_code']:
            raise BusinessValidationError("Department code cannot be empty")
        if 'dept_name' in data and not data['dept_name']:
            raise BusinessValidationError("Department name cannot be empty")
        if 'branch' in data and not data['branch']:
            raise BusinessValidationError("Branch cannot be empty")